# Yapılacaklar Uygulaması

MBP 207 Görsel Programlama dersi dönem sonu projesi · Şube 2, Grup 04 (S2_G04)

Görevleri, son tarihleri ve hatırlatıcıları tek yerde toplayan, CustomTkinter ile yazılmış ve verileri SQLite'ta tutan bir masaüstü yapılacaklar uygulaması.

<p align="center">
  <img src="gorseller/03_odak.png" width="820" alt="Odak sayfası">
</p>

## Grup üyeleri ve görev dağılımı

| Üye | GitHub | Model sınıfları | Arayüz dosyaları | Diğer |
|---|---|---|---|---|
| Semi Karakan | [semikarakan](https://github.com/semikarakan) | `VeriTabani`, `Kullanici` | `main.py`, `tema.py`, `pencere_giris.py`, `pencere_ana.py`, `sayfa_odak.py` | `veritabani.sql`, README |
| Emre Özel | [emreoozel](https://github.com/emreoozel) | `Gorev`, `TekrarliGorev`, `Hatirlatici` | `sayfa_gorevler.py`, `pencere_detay.py`, `sayfa_hatirlaticilar.py` | `.gitignore`, `requirements.txt`, sınıf diyagramı |
| Emre Özbek | [Justemre9](https://github.com/Justemre9) | `Kategori`, `GorevYoneticisi` | `sayfa_kategoriler.py`, `sayfa_istatistik.py` | ekran görüntüleri, sunum |

## Projenin amacı

Gün içinde yapılması gereken işler çoğu zaman farklı yerlere not edilir ve son tarihi geçen görevler fark edilmeden kalır. Bu uygulamanın amacı kullanıcının görevlerini, son tarihlerini ve hatırlatıcılarını tek bir yerde tutması; hangi görevin bugün, hangisinin yakında bittiğini ve hangilerinin geciktiğini bir bakışta görebilmesidir.

Uygulamada yapılabilenler:

- Kayıt olma ve giriş yapma. Her kullanıcı yalnızca kendi görevlerini ve hatırlatıcılarını görür.
- Görev ekleme, listeleme, güncelleme ve silme. Her görevin başlığı, açıklaması, kategorisi, son tarihi ve önceliği vardır.
- Tekrarlı görevler (günlük, haftalık, aylık). Tamamlanınca bir sonraki tarihe kendiliğinden kayar.
- Görevleri başlığa göre arama ve durumuna göre filtreleme (Tümü, Bekleyen, Tamamlanan, Geciken).
- Kategori ekleme, güncelleme ve silme. Her kategorinin bir rengi ve ilerleme çubuğu vardır.
- Görevlere tarih ve saatli hatırlatıcı ekleme. Zamanı gelen hatırlatıcı, uygulama açıkken ekrana mesaj olarak gelir.
- İstatistik sayfasında tamamlanma yüzdesi, kategori ve öncelik dağılımı, geciken görevler.
- Açık ve koyu tema.

## Ekranlar

Ekran görüntüleri örnek verilerle alınmıştır.

### Giriş ve kayıt

<p align="center">
  <img src="gorseller/01_giris.png" width="300" alt="Giriş penceresi">
  &nbsp;&nbsp;
  <img src="gorseller/02_kayit.png" width="300" alt="Kayıt penceresi">
</p>

Uygulama giriş penceresiyle açılır. "Kayıt ol" düğmesine basınca aynı pencere kayıt formuna döner ve ad soyad alanı eklenir.

- Kullanıcı adı en az 3 karakter olmalı ve boşluk içermemeli, şifre en az 4 karakter olmalı, ad soyad boş bırakılamaz.
- Alınmış bir kullanıcı adıyla kayıt olunamaz.
- Yanlış şifre ya da olmayan kullanıcı için hata mesajı çıkar.
- "Göster" düğmesi şifreyi gösterir ya da gizler. Enter tuşu formu gönderir.

### Odak sayfası

<p align="center">
  <img src="gorseller/03_odak.png" width="820" alt="Odak sayfası">
</p>

Girişten sonra açılan ana sayfa. Üstteki kubbe, bugünü ortada gösteren ve 4 gün öncesinden 4 gün sonrasına kadar uzanan bir takvimdir. Her görev, son tarihinin olduğu güne bir simgeyle yerleşir:

| Simge | Anlamı |
|---|---|
| Kırmızı çalar saat | Şu an ortada gösterilen görev |
| Yeşil tik | Tamamlanmış görev |
| Kırmızı ünlem | Son tarihi geçmiş görev |
| Zil | Açık hatırlatıcısı olan görev |
| Sarı saat | Bekleyen görev |

Ortada son tarihi en yakın bekleyen görev gösterilir; gecikmiş görev varsa sıra ondan başlar. "Yapıldı", "Düzenle" ve "Sil" düğmeleri bu görev için çalışır; ‹ ve › okları sıradaki görevler arasında gezdirir. Alttaki "Sıradaki" bölümünde sonraki üç görev ve kalan günleri görünür. Üstte günün tarihi, bekleyen ve geciken görev sayısı yazar.

### Görevler

<p align="center">
  <img src="gorseller/05_gorevler.png" width="820" alt="Görevler sayfası">
</p>

Görevlerin tamamı kart olarak listelenir. Kartta kategori, son tarih, kalan gün, tekrar ve hatırlatıcı bilgisi ile öncelik etiketi bulunur.

- Bir karta tıklanınca görev sağdaki formda açılır; "Kaydet" günceller, "Sil" onay sorup siler, "Temizle" formu yeni görev için boşaltır.
- Karttaki yuvarlak simgeye tıklanınca görev tamamlanır ya da geri alınır. Tamamlanan görevin başlığı üstü çizili görünür.
- Tekrarlı bir görev tamamlanınca günlükse 1, haftalıksa 7, aylıksa 30 gün ileri kayar.
- Son tarihi geçen görev kırmızı ünlemle ve "N gün gecikti" yazısıyla gösterilir.
- Arama kutusu başlığa göre süzer, üstteki düğmeler duruma göre filtreler.
- Başlık boş olamaz ve en fazla 50 karakter olabilir. Tarih `GG.AA.YYYY` biçiminde girilmelidir (`32.13.2026` ya da `yarın` gibi girişler hata verir). "Bugün" düğmesi bugünün tarihini yazar.
- Bir görev silinince ona bağlı hatırlatıcılar da silinir.

### Görev detayı

<p align="center">
  <img src="gorseller/06_gorev_detay.png" width="340" alt="Görev detayı penceresi">
</p>

Bir karta çift tıklanınca açılan ayrı pencere. Görevin kategorisini, önceliğini, durumunu, son tarihini, türünü (normal ya da tekrarlı) ve hatırlatıcılarını gösterir. Buradan görev tamamlanabilir ya da düzenlemeye geçilebilir.

### Hatırlatıcılar

<p align="center">
  <img src="gorseller/07_hatirlaticilar.png" width="820" alt="Hatırlatıcılar sayfası">
</p>

Hatırlatıcılar Bugün, Yaklaşan, Geçmiş ve Kapalı olarak gruplanır ve tarih ile saate göre sıralanır.

- Sağdaki formdan bir göreve tarih, saat ve mesaj ile hatırlatıcı eklenir; listeden seçilen hatırlatıcı güncellenir ya da silinir.
- Saat `SS:DD` biçiminde girilmelidir (`25:61` gibi girişler hata verir).
- Uygulama açıkken hatırlatıcılar her dakika kontrol edilir ve zamanı gelenler mesaj kutusunda gösterilir.
- "Kapat" düğmesi hatırlatıcıyı silmeden kapatır.

### Kategoriler

<p align="center">
  <img src="gorseller/08_kategoriler.png" width="820" alt="Kategoriler sayfası">
</p>

İlk çalıştırmada Okul, İş, Ev ve Kişisel kategorileri kendiliğinden eklenir. Her kartta kategorideki görev sayısı ve tamamlanma yüzdesi görünür.

- Sağdaki formdan beş renkten biri seçilerek kategori eklenir ya da güncellenir.
- Aynı isimde ikinci bir kategori eklenemez.
- İçinde görev olan kategori silinemez; önce görevlerin taşınması ya da silinmesi istenir.

### İstatistik

<p align="center">
  <img src="gorseller/09_istatistik.png" width="820" alt="İstatistik sayfası">
</p>

Toplam, tamamlanan, bekleyen ve geciken görev sayıları; genel tamamlanma yüzdesi; bugün ve bu hafta teslim edilecek görev sayısı; kategorilere ve önceliğe göre dağılım; geciken görevlerin listesi.

### Koyu mod

<p align="center">
  <img src="gorseller/04_odak_koyu.png" width="405" alt="Koyu modda Odak sayfası">
  &nbsp;
  <img src="gorseller/10_gorevler_koyu.png" width="405" alt="Koyu modda Görevler sayfası">
</p>

Sol menünün altındaki "Koyu" ya da "Açık" düğmesi temayı değiştirir. "Çıkış" düğmesi hesaptan çıkar ve giriş penceresine geri döner.

## Kurulum ve çalıştırma

**Gereksinimler**

- Python 3.10 veya üstü (kodda `match / case` kullanıldığı için)
- CustomTkinter (`requirements.txt` içinde)
- SQLite Python ile birlikte gelir, ayrıca kurulum gerekmez.

**PyCharm ile**

1. Depoyu klonlayın ya da zip dosyasını açın.
2. PyCharm'da File → Open ile proje klasörünü açın (zip'te `kod` klasörü).
3. Python yorumlayıcısının 3.10 veya üstü olduğunu kontrol edin.
4. `requirements.txt` dosyasını açınca çıkan "Install requirements" uyarısına tıklayın ya da terminale `pip install -r requirements.txt` yazın.
5. `main.py` dosyasını açıp Run düğmesine basın.

**Komut satırından**

```
git clone https://github.com/emreoozel/S2_G04_YapilacaklarUygulamasi.git
cd S2_G04_YapilacaklarUygulamasi
pip install -r requirements.txt
python main.py
```

İlk çalıştırmada aynı klasörde `yapilacaklar.db` dosyası oluşur ve dört varsayılan kategori eklenir. Uygulamayı kullanmak için önce "Kayıt ol" ile bir hesap oluşturun.

## Kullanılan GUI modülü

Arayüz **CustomTkinter** ile yazıldı. Kullanılan bileşenler: `CTk`, `CTkToplevel`, `CTkFrame`, `CTkScrollableFrame`, `CTkLabel`, `CTkButton`, `CTkEntry`, `CTkTextbox`, `CTkOptionMenu`, `CTkSegmentedButton` ve `CTkProgressBar`.

Bunlara ek olarak:

- Odak sayfasındaki kubbe takvim ve giriş penceresinin üst kısmı tkinter `Canvas` ile çizildi.
- Uyarı, hata, bilgi ve onay mesajları için `tkinter.messagebox` kullanıldı.

Uygulamada üç pencere vardır: giriş/kayıt penceresi, beş sayfalı ana pencere ve görev detayı penceresi.

## Veri tabanı

Veriler **SQLite** veri tabanında (`yapilacaklar.db`) tutulur ve Python'un `sqlite3` modülüyle kullanılır. Bütün SQL sorguları `VeriTabani` sınıfında (`veritabani.py`) toplanmıştır; diğer dosyalarda SQL yoktur. Sorgularda değerler `?` ile parametre olarak verilir ve yabancı anahtar kontrolü `PRAGMA foreign_keys = ON` ile açılır.

| Tablo | Sütunlar | Bağlantı |
|---|---|---|
| `kullanicilar` | `id`, `kullanici_adi` (benzersiz), `sifre`, `ad_soyad` | |
| `kategoriler` | `id`, `ad` (benzersiz), `renk` | |
| `gorevler` | `id`, `kullanici_id`, `kategori_id`, `baslik`, `aciklama`, `son_tarih`, `oncelik`, `durum`, `tekrar` | `kullanici_id` → `kullanicilar.id`, `kategori_id` → `kategoriler.id` |
| `hatirlaticilar` | `id`, `gorev_id`, `tarih`, `saat`, `mesaj`, `aktif` | `gorev_id` → `gorevler.id` |

Bir kullanıcının birden çok görevi, bir kategorinin birden çok görevi ve bir görevin birden çok hatırlatıcısı olabilir. Tabloların `CREATE TABLE` komutları, örnek veriler ve uygulamanın kullandığı sorgular `veritabani.sql` dosyasındadır.

## Sınıf yapısı

| Sınıf | Dosya | Görevi |
|---|---|---|
| `Kullanici` | `kullanici.py` | Kullanıcı bilgisi; şifre gizli (`__sifre`) tutulur ve `sifre_kontrol` ile karşılaştırılır |
| `Kategori` | `kategori.py` | Kategori adı ve rengi, görev sayısı |
| `Gorev` | `gorev.py` | Görev bilgileri, tamamlama, kalan gün ve gecikme hesabı |
| `TekrarliGorev` | `gorev.py` | `Gorev` sınıfından türer; `tamamla()` metodu görevi bitirmek yerine sonraki tarihe kaydırır |
| `Hatirlatici` | `hatirlatici.py` | Tarih ve saat kontrolü, zamanı geldi mi hesabı |
| `GorevYoneticisi` | `yonetici.py` | Görev listesi üzerinde sayma, filtreleme, arama ve istatistik hesapları |
| `VeriTabani` | `veritabani.py` | Bağlantı, tabloların oluşturulması ve bütün sorgular |

- **Kalıtım:** `TekrarliGorev`, `Gorev` sınıfından türer; `tamamla()` ve `tur()` metotlarını kendine göre yeniden yazar.
- **Kapsülleme:** `Kullanici`, `Gorev`, `Hatirlatici` ve `Kategori` sınıflarında değerler `@property` ve setter'lar üzerinden kontrol edilerek atanır; hatalı değerde anlamlı bir hata mesajı verilir.

Arayüz tarafındaki sınıflar: `GirisPenceresi`, `AnaPencere`, `MenuDugmesi`, `OdakSayfasi`, `GorevSayfasi`, `GorevKarti`, `GorevDetayPenceresi`, `HatirlaticiSayfasi`, `HatirlaticiKarti`, `KategoriSayfasi`, `KategoriKarti`, `RenkDugmesi`, `IstatistikSayfasi` ve ortak kullanılan `Daire`.

## Proje yapısı

```
main.py                  uygulamayı başlatır (giriş penceresi → ana pencere)
veritabani.py            VeriTabani sınıfı, bütün SQL sorguları
kullanici.py             Kullanici sınıfı
gorev.py                 Gorev ve TekrarliGorev sınıfları
hatirlatici.py           Hatirlatici sınıfı
kategori.py              Kategori sınıfı
yonetici.py              GorevYoneticisi sınıfı
tema.py                  renkler ve ortak arayüz fonksiyonları
pencere_giris.py         giriş ve kayıt penceresi
pencere_ana.py           ana pencere ve sol menü
pencere_detay.py         görev detayı penceresi
sayfa_odak.py            Odak sayfası
sayfa_gorevler.py        Görevler sayfası
sayfa_hatirlaticilar.py  Hatırlatıcılar sayfası
sayfa_kategoriler.py     Kategoriler sayfası
sayfa_istatistik.py      İstatistik sayfası
veritabani.sql           tablolar, örnek veriler ve sorgular
requirements.txt         gerekli kütüphane (customtkinter)
gorseller/               README'deki ekran görüntüleri
```

## GitHub depo bağlantısı

https://github.com/emreoozel/S2_G04_YapilacaklarUygulamasi

## Yapay Zekâ Kullanım Beyanı

