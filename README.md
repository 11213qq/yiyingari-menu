# Yiyingari — yerel site kopyası

Kaynak: https://yiyingari-api.onrender.com/ — 12 Aralık 2026.

## Çalıştırma

Python 3 ile proje klasöründe:

```powershell
python -m pip install -r requirements.txt
python server.py
```

Tarayıcıda http://localhost:4173 adresini açın. Menü: http://localhost:4173/menu.html.

Özgün siteden indirilen dosyalar temel alınarak ana ekran, kaydırmasız ve mobil uyumlu iki butonlu giriş olarak düzenlenmiştir. Menü kategorileri, ürün fiyatları, masa listesi ve ürün çarkı kullanılabilir. Ürün detaylarında porsiyon başına örnek kalori, protein, karbonhidrat ve yağ değerleri bulunur; bunlar doğrulanmış besin verileri değildir. Çarkın tarayıcı başına 24 saatlik sınırı korunmuştur.

## Sunucu sınırları

Fiyat ve stok bilgileri `snapshot/prices.json` içindeki indirme anına ait verilerdir; canlı senkronizasyon değildir.

Ana ekrandaki yeni hikâye sistemi `assets/stories.js` ve `server.py` ile çalışır. Fotoğraflar `.data/stories.sqlite` içinde tutulur ve 24 saat sonra listeden kaldırılır; sonraki liste isteğinde süresi dolan kayıtlar silinir. Fotoğraf metadata bilgileri yeniden JPEG kodlama sırasında temizlenir. Kullanıcı adı ve paylaşım onayı gerekir. Örnek hikâyeler tanıtım içeriği olarak etiketlidir; profil fotoğrafları Random User örnek portre servisinden alınmıştır. Paylaşımlar bu sunucuya bağlanan ziyaretçilere açıktır; mevcut localhost önizlemesi internete yayınlanmış değildir.

Mobil kamera düğmesi cihazın çekim ekranını, masaüstünde ise izinli canlı kamera önizlemesini kullanır. Kamera erişimi HTTPS veya localhost gerektirir. Dosya seçimi ayrıca kullanılabilir. Canlı yayına geçmeden önce kullanıcı doğrulama, içerik denetimi, silme/şikâyet akışı ve kalıcı sunucu depolaması eklenmelidir. Mevcut sistem yerel geliştirme içindir. Fotoğrafla fal servisi bağlı değildir.

## İllüstrasyon

En güncel tasarım `assets/home-v2.css` ile uygulanır. Yeni “Kuşadası’nın Denizden Gelen Lezzetleri” referansı; balık logolu başlık, Instagram bağlantısı, hikâye halkaları, ikonlu oval butonlar ve turkuaz alt bar içerir. Hikâye Ekle sol üst açılır menüdedir. Önceki beyaz alt bar tasarımının yerini alır.

Güncel arka plan: `assets/sea-flavours.webp` (özgün: `assets/sea-flavours.png`). Yerleşik imagegen ile kullanıcı referansı düzenlendi. İstem: “Preserve portrait dark teal sky, rope net top right, Kusadasi sunset castle at 40–50%, waterline 58%, underwater sunbeams/fish at 70–78%, rocks and ropes at bottom. Remove all logo/text/icons/story circles/headline/buttons/bottom navigation and indicator, reconstruct clean background without UI.” Allura yazı tipi Google Fonts’tan yerel olarak alınmıştır; lisansı `assets/fonts/Allura-OFL.txt` içindedir.

## Balıkçı Hasan

Beklerken Oyna iki seçenek açar: Balıkçı Hasan ve Deniz Eşleştirme. Hasan oyunu tam ekran bir dialog içinde çalışır. Dokunma, fare tıklaması veya boşluk tuşu oltayı aşağı bırakır. Balıkla çarpışan olta balığı yukarı çeker; yüzeye gelen her balık 1 puandır. Tur 45 saniyedir. Duraklatma, tekrar oynama ve bu tarayıcıya ait rekor kaydı vardır. Sekme arka plana geçtiğinde oyun duraklar.

Kod: `assets/hasan.js`, stil: `assets/hasan.css`. Sahne: `assets/hasan-scene.webp`; özgün çıktı: `assets/hasan-scene.png`. Sahne yerleşik imagegen ile kullanıcı referansından düzenlendi. İstem: “Preserve cheerful illustrated Turkish fisherman in boat, curved rod, Kusadasi castle, sky and underwater cross-section. Waterline at 39%, rod tip at x=63%, y=14%. Remove score/timer/pause UI, all fish, line, bobber and hook; reconstruct clean water. No text or UI.” Hareketli balıklar, olta ve puanlar oyun kodunda çizilir.

Güncel ana ekran kullanıcı tarafından verilen restoran referansına göre düzenlenmiştir. `assets/reference-home.css` yerleşimi yönetir. Sol üstte Hikâye Ekle, üstte hikâye fotoğrafları, merkezde oval menü ve çark butonları, altta oyun/fal/değerlendirme kısayolları vardır. Değerlendirme yalnızca tarayıcıda kaydedilir; dış platforma gönderilmez. Fal servisi bağlı değildir.

Güncel arka plan `assets/coastal-reference.webp` (özgün PNG: `assets/coastal-reference.png`). Yerleşik imagegen aracına verilen düzenleme istemi: “Clean background plate from the supplied restaurant reference. Preserve portrait composition, petrol teal sea texture, Kusadasi castle sunset panorama at 25–46%, sun, waves, underwater fish and fishing net. Remove logo, text, hamburger, story circles, buttons, bottom panel, all icons and home indicator; reconstruct underlying texture. No UI or text.”

Yerleşik imagegen aracıyla üretildi. Proje varlığı: `assets/sea-illustration.webp`; özgün çıktı: `assets/sea-illustration.png`.

Üretim istemi: Portrait 2:3 premium hand-painted editorial illustration for a Turkish Aegean seafood restaurant mobile website background. Deep midnight teal sea, flowing turquoise engraved waves, silver sardines in curved schools, small fishing boat and distant Kusadasi coastal silhouettes, warm cream sun, coral accents. Mediterranean vintage travel poster with textured gouache and linocut. Detail at edges and bottom, calm dark teal central negative space for white heading and buttons, calm top for story thumbnails. No photography, lettering, logos or UI.

## Dosyalar

- `index.html`, `menu.html`: özgün sayfalar
- `assets/`: özgün stil, kod, font ve görseller
- `snapshot/manifest.json`: indirilen kaynaklar, boyutları ve SHA-256 özetleri
- `tools/mirror.py`: herkese açık kaynakları yeniden indirme aracı; yerel düzenlemelerin üzerine yazar
- `server.py`: yerel geliştirme sunucusu; üretim yayını için tasarlanmamıştır

Yeni düzenlemelere başlamadan önce mevcut kopyayı yedekleyin. Sunucu kaynak kodu ve yönetim paneli gibi bağlantısı yayınlanmamış bölümler bu kopyanın kapsamında değildir.
