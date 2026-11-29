# Site üretim araçları

Turkuaz Web Bursa sitesinin sayfalarını üreten Python dosyaları (sadece Python 3 gerekir).

- `home.py` - Ana sayfayı (`index.html`) üretir
- `gen.py` - Alt sayfaları (hizmetler, rehberler, Bursa sayfası), `sitemap.xml` ve `robots.txt` dosyalarını üretir
- `content.py` - Alt sayfaların metinleri (`gen.py` kullanır)

## Kullanım
```
python3 tools/home.py
python3 tools/gen.py
```
Çalıştırınca depodaki `index.html`, alt sayfalar ve `sitemap.xml` yeniden oluşur.

**Not:** `gen.py` ana sayfanın başlığını ve yüzen butonlarını `index.html`'den okur. Önce `home.py`, sonra `gen.py` çalıştırın.
