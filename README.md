# Kütüphane Yönetim Sistemi (Python)

Python ile geliştirilmiş, verileri metin dosyalarında (`.txt`) saklayan konsol tabanlı bir kütüphane otomasyon uygulamasıdır. Herhangi bir harici veritabanı veya üçüncü parti kütüphane kullanmadan; temel veri yapıları, döngüler ve dosya okuma/yazma işlemleriyle üye ve kitap takibi yapılmasını sağlar.

## Ekran Görüntüleri

**Üye Listeleme Ekranı**
![Üye Listesi](kullanicilar_ekran.png)

**Kitap Listeleme Ekranı**
![Kitap Listesi](kitaplar_ekran.png)

## Neler Yapılabilir?

* **Otomatik Dosya Oluşturma:** Program ilk kez çalıştırıldığında `kullanicilar.txt` ve `kitaplar.txt` dosyaları mevcut değilse otomatik olarak oluşturulur.
* **Üye İşlemleri:** Yeni üye ekleme (numara, ad, soyad), üye bilgilerini güncelleme, numara ile arama, kayıtlı tüm üyeleri listeleme ve üzerinde ödünç kitap bulunmayan üyeleri silme.
* **Kitap İşlemleri:** Yeni kitap ekleme (kitap no, başlık, yazar), kitap bilgilerini güncelleme, arama, mevcut/ödünç durumlarıyla tüm kitapları listeleme ve ödünçte olmayan kitapları silme.
* **Ödünç ve İade Takibi:** Üyelere kitap ödünç verme (üyenin mevcut kitap listesini ve kitabın durumunu eşzamanlı günceller) ve iade alma.
* **Veri Güvenliği:** Dosya formatının bozulmaması için girişlerde virgül kontrolü, Türkçe karakter (`UTF-8`) desteği ve üye başına maksimum 10 kitap ödünç alma sınırı bulunur.

## Proje Yapısı

* `kutuphane_otomasyonu.py` — Ana uygulama kodları ve menü sistemi.
* `kullanicilar.txt` — Üye kayıtlarının tutulduğu veri dosyası (çalıştırıldığında otomatik oluşur).
* `kitaplar.txt` — Kitap kayıtlarının tutulduğu veri dosyası (çalıştırıldığında otomatik oluşur).

## Kurulum ve Çalıştırma

Bilgisayarınızda **Python 3** yüklü olması yeterlidir.

1. Projeyi bilgisayarınıza indirin:
```bash
git clone https://github.com/Esma123455/kutuphane-otomasyonu-python.git
```
