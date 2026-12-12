"""Local static site with captured public API data. No production writes."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
import base64
import io
import sqlite3
import time
import uuid
import os
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent
DATA = Path(os.environ.get('DATA_DIR', str(ROOT / '.data'))).resolve()
DATA.mkdir(exist_ok=True)
def database():
    db = sqlite3.connect(DATA / 'stories.sqlite')
    db.execute('CREATE TABLE IF NOT EXISTS stories (id TEXT PRIMARY KEY, name TEXT, created INTEGER, image BLOB)')
    return db

class Handler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        target = Path(super().translate_path(path)).resolve()
        try:
            relative = target.relative_to(ROOT)
        except ValueError:
            return str(ROOT / '__not_found__')
        if any(part.startswith('.') for part in relative.parts) or target == DATA or DATA in target.parents:
            return str(ROOT / '__not_found__')
        return str(target)

    def list_directory(self, path):
        self.send_error(404)
        return None

    def reply(self, status, value):
        body = json.dumps(value, ensure_ascii=False).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        route = self.path.split('?', 1)[0]
        if route == '/api/stories':
            with database() as db:
                db.execute('DELETE FROM stories WHERE created < ?', (int(time.time()*1000)-86400000,))
                rows = db.execute('SELECT id,name,created FROM stories ORDER BY created DESC LIMIT 40').fetchall()
            return self.reply(200, {'stories': [dict(zip(('id','name','created'), r)) for r in rows]})
        if route.startswith('/api/stories/'):
            with database() as db:
                row = db.execute('SELECT image FROM stories WHERE id=? AND created>?', (route.rsplit('/',1)[1], int(time.time()*1000)-86400000)).fetchone()
            if not row:
                return self.reply(404, {'error':'Hikâye bulunamadı veya süresi doldu.'})
            self.send_response(200)
            self.send_header('Content-Type','image/jpeg')
            self.send_header('Content-Length',str(len(row[0])))
            self.send_header('X-Content-Type-Options','nosniff')
            self.end_headers()
            self.wfile.write(row[0])
            return
        if route.startswith('/.data/') or route.startswith('/tools/'):
            return self.reply(404, {'error':'Bulunamadı'})
        if route == '/api/prices':
            self.path = '/snapshot/' + route.rsplit('/', 1)[1] + '.json'
        return super().do_GET()

    def do_POST(self):
        if self.path == '/api/stories':
            if self.headers.get('Origin') and self.headers['Origin'] not in ('http://' + self.headers.get('Host',''), 'https://' + self.headers.get('Host','')):
                return self.reply(403, {'error':'Geçersiz kaynak.'})
            try:
                size = int(self.headers.get('Content-Length', '0'))
                if not 0 < size <= 5000000:
                    return self.reply(413, {'error':'Fotoğraf en fazla 5 MB olabilir.'})
                data = json.loads(self.rfile.read(size))
                name = str(data.get('name','')).strip()
                if not 1 <= len(name) <= 24 or data.get('public') is not True:
                    return self.reply(400, {'error':'Kullanıcı adı ve paylaşım onayı gerekli.'})
                raw = base64.b64decode(data['image'].split(',',1)[1], validate=True)
                with Image.open(io.BytesIO(raw)) as original:
                    if original.width * original.height > 20000000:
                        return self.reply(400, {'error':'Fotoğraf boyutunu küçültün.'})
                    image = ImageOps.exif_transpose(original).convert('RGB')
                    image.thumbnail((1200,1200))
                    output = io.BytesIO()
                    image.save(output,format='JPEG',quality=85)
                created = int(time.time()*1000)
                with database() as db:
                    if db.execute('SELECT COUNT(*) FROM stories WHERE created>?',(created-60000,)).fetchone()[0] >= 10:
                        return self.reply(429, {'error':'Çok fazla yükleme var; bir dakika sonra tekrar deneyin.'})
                    story_id = uuid.uuid4().hex
                    db.execute('INSERT INTO stories VALUES (?,?,?,?)',(story_id,name,created,output.getvalue()))
                return self.reply(201, {'id':story_id,'created':created})
            except (ValueError,KeyError,IndexError,OSError,Image.DecompressionBombError):
                return self.reply(400, {'error':'Geçerli bir fotoğraf yükleyin.'})
        body = json.dumps({'error': 'Bu özellik özgün sunucu ve servis yapılandırması gerektiriyor. Yerel kopyada henüz bağlı değil.'}, ensure_ascii=False).encode('utf-8')
        self.send_response(503)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--port', type=int, default=int(os.environ.get('PORT','4173')))
    args = parser.parse_args()
    server = ThreadingHTTPServer((os.environ.get('HOST','127.0.0.1'), args.port), partial(Handler, directory=str(ROOT)))
    print(f'Yiyingari: http://localhost:{args.port}', flush=True)
    server.serve_forever()
