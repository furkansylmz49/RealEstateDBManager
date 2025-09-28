# Emlak Veritabanı Yönetimi Projesi

## Proje Hakkında

Bu proje, **Python ile MySQL veritabanı kullanımını öğrenmek ve deneyimlemek** amacıyla geliştirilmiştir. Projede Kaggle üzerinden elde edilen emlak verileri kullanılarak, Excel dosyalarından veri alınmış, bir MySQL veritabanına yüklenmiş ve Python üzerinden SQL sorguları ile veritabanı yönetimi gerçekleştirilmiştir.

Temel amaçlar:

- Excel’den veri alıp MySQL veritabanına yüklemeyi öğrenmek.
- MySQL üzerinde temel SQL sorgularını (SELECT, INSERT, WHERE, ORDER BY vb.) kullanabilmek.
- Python’un `pymysql` kütüphanesi ile veritabanı bağlantısı ve sorgulama yapmak.
- Filtreleme ve sıralama gibi basit kullanıcı menüleri ile veritabanı işlemlerini uygulamalı olarak denemek.

Bu proje basit bir veri yönetimi sistemi olmasına rağmen, benim için **yeni öğrenilen konuları pratikte uygulamak** açısından oldukça faydalı olmuştur. Python ve MySQL entegrasyonu konusunda önemli tecrübeler kazanılmıştır.

---

## Proje Özellikleri

- **Excel’den Veri Alma:** `pandas` kütüphanesi kullanılarak Excel dosyalarından veri okunur.
- **Veritabanı Bağlantısı:** `pymysql` ile MySQL veritabanına bağlanılır.
- **Veri Yükleme:** Excel verileri, veritabanında oluşturulmuş `Emlak` tablosuna yüklenir.
- **Filtreleme ve Sıralama:** Kullanıcı menüsü üzerinden:
  - Tüm ürünleri listeleme
  - Oda tipine göre filtreleme
  - Fiyata göre sıralama
- **Hata Kontrolü:** Veritabanına eklenen verilerin daha önce eklenip eklenmediği kontrol edilir.

---

## Kullanılan Teknolojiler

- Python 3.13
- Pandas
- PyMySQL
- python-dotenv
- openpyxl
- MySQL / phpMyAdmin

---

## Dosya Yapısı

```
EmlakFlitreleme/
│
├── main.py            # Programın ana çalıştırma dosyası
├── database.py        # Veritabanı bağlantısı ve veri yükleme sınıfı
├── utils.py           # Yardımcı fonksiyonlar: filtreleme, menü ve çıktı
├── EmlakData.xlsx     # Kaggle üzerinden alınmış Excel veri dosyası
├── .env               # Veritabanı bağlantı bilgilerini tutar (gizli)
├── requirements.txt   # Projede kullanılan kütüphaneler
└── README.md          # Proje açıklamaları ve kullanım rehberi
```

---

## Kullanım

1. **Ortam değişkenlerini ayarlayın (.env):**

```env
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=
MYSQL_DATABASE=FurkanSylmz
```

2. **Gerekli kütüphaneleri yükleyin:**

```bash
pip install -r requirements.txt
```

3. **Projeyi çalıştırın:**

```bash
python main.py
```

4. **Menü üzerinden verileri filtreleyebilir veya sıralayabilirsiniz.**

---

## Veritabanı Yapısı

- Tablo Adı: `Emlak`
- Sütunlar:
  - `id` : INT, birincil anahtar
  - `baslik` : VARCHAR(50), ilan başlığı
  - `fiyat` : INT, ilan fiyatı (TL)
  - `oda` : VARCHAR(50), oda sayısı
  - `m2` : INT, metrekare

### PHPMyAdmin Görseli

![Veritabanı Görseli](/Users/furkansoylemez/Desktop/Ekran Resmi 2025-09-28 19.43.08.png
)  

---

## Öğrenilenler ve Deneyimler

- Excel’den verileri MySQL veritabanına yükleme süreci.
- SQL sorgularını Python üzerinden `pymysql` ile çalıştırma.
- Filtreleme ve sıralama işlemlerinin SQL ile uygulanması.
- Python’da sınıf yapısı ve OOP kullanarak veritabanı yönetimi.
- `.env` dosyası kullanarak bağlantı bilgilerini güvenli tutma.

Bu proje basit bir uygulama olmasına rağmen, **Python ve MySQL entegrasyonunu öğrenmek ve SQL becerilerini geliştirmek** için önemli bir adım olmuştur.

---

## Lisans

Bu proje kişisel eğitim amaçlı geliştirilmiştir.

