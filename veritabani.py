import sqlite3


class VeriTabani:
    def __init__(self, dosya_adi="yapilacaklar.db"):
        self.baglanti = sqlite3.connect(dosya_adi)
        self.imlec = self.baglanti.cursor()
        self.imlec.execute("PRAGMA foreign_keys = ON")
        self.tablolari_olustur()
        self.varsayilan_kategorileri_ekle()

    def tablolari_olustur(self):
        self.imlec.execute("""CREATE TABLE IF NOT EXISTS kullanicilar (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            kullanici_adi TEXT NOT NULL UNIQUE,
            sifre TEXT NOT NULL,
            ad_soyad TEXT NOT NULL)""")

        self.imlec.execute("""CREATE TABLE IF NOT EXISTS kategoriler (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ad TEXT NOT NULL UNIQUE,
            renk TEXT NOT NULL DEFAULT '#3B8ED0')""")

        self.imlec.execute("""CREATE TABLE IF NOT EXISTS gorevler (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            kullanici_id INTEGER NOT NULL,
            kategori_id INTEGER NOT NULL,
            baslik TEXT NOT NULL,
            aciklama TEXT,
            son_tarih TEXT NOT NULL,
            oncelik TEXT NOT NULL,
            durum INTEGER NOT NULL DEFAULT 0,
            tekrar TEXT,
            FOREIGN KEY (kullanici_id) REFERENCES kullanicilar(id),
            FOREIGN KEY (kategori_id) REFERENCES kategoriler(id))""")

        self.imlec.execute("""CREATE TABLE IF NOT EXISTS hatirlaticilar (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            gorev_id INTEGER NOT NULL,
            tarih TEXT NOT NULL,
            saat TEXT NOT NULL,
            mesaj TEXT,
            aktif INTEGER NOT NULL DEFAULT 1,
            FOREIGN KEY (gorev_id) REFERENCES gorevler(id))""")

        self.baglanti.commit()

    def varsayilan_kategorileri_ekle(self):
        self.imlec.execute("SELECT COUNT(*) FROM kategoriler")
        sayi = self.imlec.fetchone()[0]
        if sayi > 0:
            return

        kategoriler = [("Okul", "#3B8ED0"), ("İş", "#E8912D"), ("Ev", "#2FA572"), ("Kişisel", "#8E6BD8")]
        for ad, renk in kategoriler:
            self.imlec.execute("INSERT INTO kategoriler (ad, renk) VALUES (?, ?)", (ad, renk))
        self.baglanti.commit()

    def kullanici_ekle(self, kullanici_adi, sifre, ad_soyad):
        try:
            self.imlec.execute("INSERT INTO kullanicilar (kullanici_adi, sifre, ad_soyad) VALUES (?, ?, ?)",
                               (kullanici_adi, sifre, ad_soyad))
            self.baglanti.commit()
        except sqlite3.IntegrityError:
            raise Exception("Bu kullanıcı adı alınmış")

    def kullanici_bul(self, kullanici_adi):
        self.imlec.execute("SELECT id, kullanici_adi, sifre, ad_soyad FROM kullanicilar WHERE kullanici_adi = ?",
                           (kullanici_adi,))
        return self.imlec.fetchone()

    def kategorileri_listele(self):
        self.imlec.execute("SELECT id, ad, renk FROM kategoriler ORDER BY id")
        return self.imlec.fetchall()

    def kategori_ekle(self, ad, renk):
        try:
            self.imlec.execute("INSERT INTO kategoriler (ad, renk) VALUES (?, ?)", (ad, renk))
            self.baglanti.commit()
        except sqlite3.IntegrityError:
            raise Exception("Bu isimde bir kategori zaten var")

    def kategori_guncelle(self, kategori_id, ad, renk):
        try:
            self.imlec.execute("UPDATE kategoriler SET ad = ?, renk = ? WHERE id = ?", (ad, renk, kategori_id))
            self.baglanti.commit()
        except sqlite3.IntegrityError:
            raise Exception("Bu isimde bir kategori zaten var")

    def kategori_sil(self, kategori_id):
        try:
            self.imlec.execute("DELETE FROM kategoriler WHERE id = ?", (kategori_id,))
            self.baglanti.commit()
        except sqlite3.IntegrityError:
            raise Exception("Bu kategoriye bağlı görevler var, silinemez")

    def gorevleri_listele(self, kullanici_id):
        self.imlec.execute("""SELECT id, kullanici_id, kategori_id, baslik, aciklama, son_tarih, oncelik, durum, tekrar
            FROM gorevler WHERE kullanici_id = ? ORDER BY id""", (kullanici_id,))
        return self.imlec.fetchall()

    def gorev_ekle(self, kullanici_id, kategori_id, baslik, aciklama, son_tarih, oncelik, tekrar):
        self.imlec.execute("""INSERT INTO gorevler (kullanici_id, kategori_id, baslik, aciklama, son_tarih, oncelik, tekrar)
            VALUES (?, ?, ?, ?, ?, ?, ?)""", (kullanici_id, kategori_id, baslik, aciklama, son_tarih, oncelik, tekrar))
        self.baglanti.commit()

    def gorev_guncelle(self, gorev_id, kategori_id, baslik, aciklama, son_tarih, oncelik, tekrar):
        self.imlec.execute("""UPDATE gorevler SET kategori_id = ?, baslik = ?, aciklama = ?, son_tarih = ?,
            oncelik = ?, tekrar = ? WHERE id = ?""", (kategori_id, baslik, aciklama, son_tarih, oncelik, tekrar, gorev_id))
        self.baglanti.commit()

    def gorev_durum_guncelle(self, gorev_id, durum, son_tarih):
        self.imlec.execute("UPDATE gorevler SET durum = ?, son_tarih = ? WHERE id = ?", (durum, son_tarih, gorev_id))
        self.baglanti.commit()

    def gorev_sil(self, gorev_id):
        self.imlec.execute("DELETE FROM hatirlaticilar WHERE gorev_id = ?", (gorev_id,))
        self.imlec.execute("DELETE FROM gorevler WHERE id = ?", (gorev_id,))
        self.baglanti.commit()

    def hatirlaticilari_listele(self, kullanici_id):
        self.imlec.execute("""SELECT hatirlaticilar.id, hatirlaticilar.gorev_id, hatirlaticilar.tarih,
            hatirlaticilar.saat, hatirlaticilar.mesaj, hatirlaticilar.aktif
            FROM hatirlaticilar JOIN gorevler ON hatirlaticilar.gorev_id = gorevler.id
            WHERE gorevler.kullanici_id = ? ORDER BY hatirlaticilar.id""", (kullanici_id,))
        return self.imlec.fetchall()

    def gorevin_hatirlaticilari(self, gorev_id):
        self.imlec.execute("SELECT id, gorev_id, tarih, saat, mesaj, aktif FROM hatirlaticilar WHERE gorev_id = ?",
                           (gorev_id,))
        return self.imlec.fetchall()

    def hatirlatici_ekle(self, gorev_id, tarih, saat, mesaj):
        self.imlec.execute("INSERT INTO hatirlaticilar (gorev_id, tarih, saat, mesaj) VALUES (?, ?, ?, ?)",
                           (gorev_id, tarih, saat, mesaj))
        self.baglanti.commit()

    def hatirlatici_guncelle(self, hatirlatici_id, gorev_id, tarih, saat, mesaj):
        self.imlec.execute("UPDATE hatirlaticilar SET gorev_id = ?, tarih = ?, saat = ?, mesaj = ?, aktif = 1 WHERE id = ?",
                           (gorev_id, tarih, saat, mesaj, hatirlatici_id))
        self.baglanti.commit()

    def hatirlatici_sil(self, hatirlatici_id):
        self.imlec.execute("DELETE FROM hatirlaticilar WHERE id = ?", (hatirlatici_id,))
        self.baglanti.commit()

    def hatirlatici_kapat(self, hatirlatici_id):
        self.imlec.execute("UPDATE hatirlaticilar SET aktif = 0 WHERE id = ?", (hatirlatici_id,))
        self.baglanti.commit()

    def kapat(self):
        self.baglanti.close()
