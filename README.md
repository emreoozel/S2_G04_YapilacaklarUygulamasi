# Yapılacaklar Uygulaması

![Odak sayfası](docs/gorseller/03_odak.png)

## Grup Üyeleri

| Ad Soyad | GitHub | Öğrenci No |
|---|---|---|
| Semi Karakan | [semikarakan](https://github.com/semikarakan) | 20242425029 |
| Emre Özel | [emreoozel](https://github.com/emreoozel) | 20252425263 |
| Emre Özbek | [Justemre9](https://github.com/Justemre9) | 20252425228 |

## Projenin Amacı

Bu projede günlük işlerimizi takip edebileceğimiz bir yapılacaklar uygulaması yaptık. Görevlere son tarih, öncelik ve kategori verilebiliyor, istenirse hatırlatıcı da eklenebiliyor. Son tarihi geçen görevler kırmızıyla gösterildiği için hangi işin geciktiği hemen görülüyor. Her kullanıcı kendi hesabıyla giriş yapıyor ve sadece kendi görevlerini görüyor.

## Ekranlar

Ekran görüntülerini örnek görevler ekleyerek aldık.

### Giriş ve Kayıt

![Giriş](docs/gorseller/01_giris.png) ![Kayıt](docs/gorseller/02_kayit.png)

Uygulama açılınca giriş ekranı geliyor. Hesabı olmayan kişi "Kayıt ol"a basıp ad soyad, kullanıcı adı ve şifresini yazarak kayıt olabiliyor. Kullanıcı adı en az 3, şifre en az 4 karakter olmalı. Aynı kullanıcı adıyla ikinci bir hesap açılamıyor, şifre yanlışsa da hata mesajı çıkıyor.

### Odak Sayfası

![Odak sayfası](docs/gorseller/03_odak.png)

Giriş yapınca ilk bu sayfa açılıyor. Üstteki yarım daire şeklindeki takvimin ortasında bugün var, iki yanında da 4 gün öncesi ve 4 gün sonrası görünüyor. Görevler son tarihlerine göre bu günlerin altına simge olarak yerleşiyor. Yeşil tik tamamlanan, kırmızı ünlem geciken, zil hatırlatıcısı olan, sarı saat de bekleyen görevleri gösteriyor.

Ortada sırası gelen görev büyük olarak yazıyor. Buradan görevi tamamlayabiliyor, düzenleyebiliyor ya da silebiliyoruz. Oklarla diğer görevlere geçilebiliyor, en altta da sıradaki görevler duruyor.

### Görevler

![Görevler](docs/gorseller/05_gorevler.png)

Bütün görevler bu sayfada listeleniyor. Sağdaki formdan yeni görev eklenebiliyor, listeden seçilen görev de güncellenip silinebiliyor. Görevin solundaki yuvarlağa tıklayınca görev tamamlanıyor, bir daha tıklayınca geri alınıyor.

Tekrarlı görevler (günlük, haftalık, aylık) tamamlanınca bitmiyor, bir sonraki tarihe geçiyor. Üstteki kutudan görev aranabiliyor, yanındaki düğmelerle de bekleyen, tamamlanan ya da geciken görevler ayrı gösterilebiliyor. Başlık boş bırakılırsa ya da tarih GG.AA.YYYY şeklinde yazılmazsa hata mesajı çıkıyor.

### Görev Detayı

![Görev detayı](docs/gorseller/06_gorev_detay.png)

Bir göreve çift tıklayınca bu pencere açılıyor. Görevin bütün bilgileri ve hatırlatıcıları burada görünüyor, görev buradan da tamamlanabiliyor.

### Hatırlatıcılar

![Hatırlatıcılar](docs/gorseller/07_hatirlaticilar.png)

Görevlere tarih ve saat vererek hatırlatıcı eklenebiliyor. Hatırlatıcılar bugün, yaklaşan, geçmiş ve kapalı diye ayrılıyor. Uygulama açıkken her dakika kontrol ediliyor ve zamanı gelen hatırlatıcı ekrana mesaj olarak geliyor. Saat SS:DD şeklinde yazılmalı, yanlış yazılırsa uyarı çıkıyor.

### Kategoriler

![Kategoriler](docs/gorseller/08_kategoriler.png)

Okul, İş, Ev ve Kişisel kategorileri ilk açılışta hazır geliyor. Yeni kategori eklenirken rengi de seçilebiliyor. Her kategoride kaç görev olduğu ve yüzde kaçının bittiği görünüyor. Aynı isimde iki kategori olamıyor, içinde görev olan bir kategori de silinemiyor.

### İstatistik

![İstatistik](docs/gorseller/09_istatistik.png)

Bu sayfada toplam, tamamlanan, bekleyen ve geciken görev sayıları, genel ilerleme yüzdesi, kategorilere ve önceliğe göre görev sayıları ve geciken görevler var.

### Koyu Mod

![Koyu mod](docs/gorseller/04_odak_koyu.png)

Sol menünün altındaki düğmeyle açık ve koyu tema arasında geçiş yapılabiliyor. Çıkış düğmesine basınca tekrar giriş ekranına dönülüyor.

## Klasör Yapısı

- app: uygulamanın bütün Python dosyaları (main.py, sınıflar, VeriTabani sınıfı ve ekranlar)
- database: veritabani.sql dosyası. Uygulama ilk açıldığında yapilacaklar.db dosyası da buraya oluşuyor.
- docs: ER diyagramı (diyagram.png ve draw.io ile açılabilen diagram.drawio) ve README'deki ekran görüntüleri

## Kurulum ve Çalıştırma

Python 3.10 veya üstü gerekiyor. SQLite Python ile birlikte geldiği için ayrıca kurmaya gerek yok, sadece customtkinter kurulmalı.

PyCharm ile çalıştırmak için:

1. Proje klasörünü PyCharm'da açın.
2. requirements.txt dosyasını açınca üstte çıkan "Install requirements" yazısına tıklayın ya da terminale `pip install -r requirements.txt` yazın.
3. app klasöründeki main.py dosyasını açıp çalıştırın.

Komut satırından:

```
pip install -r requirements.txt
python app/main.py
```

İlk çalıştırmada database klasöründe yapilacaklar.db dosyası kendiliğinden oluşuyor. Önce "Kayıt ol" ile bir hesap açıp sonra giriş yapabilirsiniz.

## Kullanılan GUI Modülü

Arayüzü CustomTkinter ile yaptık. Odak sayfasındaki takvim ve giriş ekranının üst kısmı tkinter Canvas ile çizildi. Uyarı, hata ve onay mesajları için tkinter messagebox kullandık. Uygulamada giriş/kayıt penceresi, ana pencere ve görev detay penceresi olmak üzere 3 pencere var.

## Veri Tabanı

Veri tabanı olarak SQLite kullandık. Bütün sorgular VeriTabani sınıfında yazılı. 4 tablo var:

- kullanicilar: kullanıcı adı, şifre ve ad soyad
- kategoriler: kategori adı ve rengi
- gorevler: başlık, açıklama, son tarih, öncelik, durum ve tekrar bilgisi
- hatirlaticilar: tarih, saat, mesaj ve açık/kapalı bilgisi 

![ER diyagramı](docs/diyagram.png)

Bir kullanıcı birden çok görev oluşturabiliyor, bir kategoride birden çok görev olabiliyor, bir görevin de birden çok hatırlatıcısı olabiliyor. Diyagramın düzenlenebilir hali docs/diagram.drawio dosyasında.

Tabloları oluşturan komutlar, örnek veriler ve uygulamada kullandığımız sorgular database/veritabani.sql dosyasında da var.

Projede veri tabanı dışında 6 sınıf daha var: Kullanici, Kategori, Gorev, TekrarliGorev, Hatirlatici ve GorevYoneticisi. TekrarliGorev, Gorev sınıfından kalıtım alıyor ve tamamla() metodunu kendine göre değiştiriyor.

## GitHub Deposu

https://github.com/emreoozel/S2_G04_YapilacaklarUygulamasi

## Yapay Zekâ Kullanım Beyanı

Hoca yapay zekâ kullanımına izin verdiği için projede *Claude* kullandık. Nerede kullandığımızı aşağıya yazdık.

| Nerede | Ne için kullandık |
|---|---|
| Planlama | Görevleri üçümüz arasında günlere bölmek ve dersteki konulara göre hangi yapıyı nerede kullanacağımızı çıkarmak için kullandık. |
| SQL (veritabani.sql) | Zorlandığımız kısımlarda ufak destekler aldık. |
| Örnek veriler | Örnek veri üretmesi için yardım aldık. |
| ER Diyagramı | AI'a kendi sqlimizi atıp ER diyagramı çizmesini istedik  |
| Arayüz (main.py, tema.py, pencere_.py, sayfa_.py) | CustomTkinter ekranlarının kodunu ve tasarımını (renkler, odak sayfasındaki takvim) hazırlamakta kullandık. Tasarım için ona örnek bir görsel verdik. |
| README | Bölümlerin ilk iskeletini ve ekran görüntülerini hazırlattık |
| Git | Projemiz bittikten sonra GitHub repomuzda bir eksik/hata olup olmadığını kontrol ettirdik. |
