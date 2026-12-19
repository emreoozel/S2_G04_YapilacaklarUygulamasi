PRAGMA foreign_keys = ON;


CREATE TABLE IF NOT EXISTS kullanicilar (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kullanici_adi TEXT NOT NULL UNIQUE,
    sifre TEXT NOT NULL,
    ad_soyad TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS kategoriler (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ad TEXT NOT NULL UNIQUE,
    renk TEXT NOT NULL DEFAULT '#3B8ED0'
);

CREATE TABLE IF NOT EXISTS gorevler (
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
    FOREIGN KEY (kategori_id) REFERENCES kategoriler(id)
);

CREATE TABLE IF NOT EXISTS hatirlaticilar (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    gorev_id INTEGER NOT NULL,
    tarih TEXT NOT NULL,
    saat TEXT NOT NULL,
    mesaj TEXT,
    aktif INTEGER NOT NULL DEFAULT 1,
    FOREIGN KEY (gorev_id) REFERENCES gorevler(id)
);


INSERT INTO kategoriler (ad, renk) VALUES ('Okul', '#3B8ED0');
INSERT INTO kategoriler (ad, renk) VALUES ('İş', '#E8912D');
INSERT INTO kategoriler (ad, renk) VALUES ('Ev', '#2FA572');
INSERT INTO kategoriler (ad, renk) VALUES ('Kişisel', '#8E6BD8');

INSERT INTO kullanicilar (kullanici_adi, sifre, ad_soyad) VALUES ('semi', '1234', 'Semi Karakan');

INSERT INTO gorevler (kullanici_id, kategori_id, baslik, aciklama, son_tarih, oncelik, durum, tekrar)
VALUES (1, 1, 'Projeyi yetiştir', 'Zip dosyasını Learn''e yükle', '20.12.2026', 'Yüksek', 0, NULL);
INSERT INTO gorevler (kullanici_id, kategori_id, baslik, aciklama, son_tarih, oncelik, durum, tekrar)
VALUES (1, 3, 'Market alışverişi', 'Süt, ekmek', '18.12.2026', 'Düşük', 1, NULL);
INSERT INTO gorevler (kullanici_id, kategori_id, baslik, aciklama, son_tarih, oncelik, durum, tekrar)
VALUES (1, 4, 'Spor', 'Koşu', '19.12.2026', 'Orta', 0, 'Haftalık');

INSERT INTO hatirlaticilar (gorev_id, tarih, saat, mesaj, aktif) VALUES (1, '20.12.2026', '09:00', 'Zip dosyasını kontrol et', 1);
INSERT INTO hatirlaticilar (gorev_id, tarih, saat, mesaj, aktif) VALUES (3, '19.12.2026', '18:30', 'Spor ayakkabısını al', 1);


INSERT INTO kullanicilar (kullanici_adi, sifre, ad_soyad) VALUES ('emre', '5678', 'Emre Özel');
SELECT id, kullanici_adi, sifre, ad_soyad FROM kullanicilar WHERE kullanici_adi = 'semi';


SELECT COUNT(*) FROM kategoriler;
SELECT id, ad, renk FROM kategoriler ORDER BY id;
INSERT INTO kategoriler (ad, renk) VALUES ('Spor', '#D64545');
UPDATE kategoriler SET ad = 'Sağlık', renk = '#2FA572' WHERE id = 5;
DELETE FROM kategoriler WHERE id = 5;


SELECT id, kullanici_id, kategori_id, baslik, aciklama, son_tarih, oncelik, durum, tekrar
FROM gorevler WHERE kullanici_id = 1 ORDER BY id;
INSERT INTO gorevler (kullanici_id, kategori_id, baslik, aciklama, son_tarih, oncelik, tekrar)
VALUES (1, 2, 'Rapor yaz', 'Haftalık rapor', '22.12.2026', 'Orta', NULL);
UPDATE gorevler SET kategori_id = 2, baslik = 'Raporu bitir', aciklama = 'Son hali', son_tarih = '23.12.2026',
oncelik = 'Yüksek', tekrar = NULL WHERE id = 4;
UPDATE gorevler SET durum = 1, son_tarih = '23.12.2026' WHERE id = 4;
DELETE FROM hatirlaticilar WHERE gorev_id = 4;
DELETE FROM gorevler WHERE id = 4;


SELECT hatirlaticilar.id, hatirlaticilar.gorev_id, hatirlaticilar.tarih,
hatirlaticilar.saat, hatirlaticilar.mesaj, hatirlaticilar.aktif
FROM hatirlaticilar JOIN gorevler ON hatirlaticilar.gorev_id = gorevler.id
WHERE gorevler.kullanici_id = 1 ORDER BY hatirlaticilar.id;
SELECT id, gorev_id, tarih, saat, mesaj, aktif FROM hatirlaticilar WHERE gorev_id = 1;
INSERT INTO hatirlaticilar (gorev_id, tarih, saat, mesaj) VALUES (1, '19.12.2026', '20:00', 'Slaytları topla');
UPDATE hatirlaticilar SET gorev_id = 1, tarih = '19.12.2026', saat = '21:00', mesaj = 'Slaytları birleştir', aktif = 1 WHERE id = 3;
UPDATE hatirlaticilar SET aktif = 0 WHERE id = 3;
DELETE FROM hatirlaticilar WHERE id = 3;
