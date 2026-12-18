from datetime import datetime, timedelta


class Gorev:
    def __init__(self, id, kullanici_id, kategori_id, baslik, aciklama, son_tarih, oncelik, durum):
        self.id = id
        self.kullanici_id = kullanici_id
        self.kategori_id = kategori_id
        self.baslik = baslik
        self.aciklama = aciklama
        self.son_tarih = son_tarih
        self.oncelik = oncelik
        self.durum = durum

    @property
    def baslik(self):
        return self.__baslik

    @baslik.setter
    def baslik(self, deger):
        deger = deger.strip()
        if deger == "":
            raise Exception("Görev başlığı boş olamaz")
        if len(deger) > 50:
            raise Exception("Görev başlığı en fazla 50 karakter olabilir")
        self.__baslik = deger

    @property
    def aciklama(self):
        return self.__aciklama

    @aciklama.setter
    def aciklama(self, deger):
        if deger is None:
            deger = ""
        self.__aciklama = deger.strip()

    @property
    def son_tarih(self):
        return self.__son_tarih

    @son_tarih.setter
    def son_tarih(self, deger):
        try:
            tarih = datetime.strptime(deger.strip(), "%d.%m.%Y")
        except ValueError:
            raise Exception("Son tarih GG.AA.YYYY şeklinde olmalı (örn. 20.12.2026)")
        self.__son_tarih = tarih.strftime("%d.%m.%Y")

    @property
    def oncelik(self):
        return self.__oncelik

    @oncelik.setter
    def oncelik(self, deger):
        if deger not in ["Düşük", "Orta", "Yüksek"]:
            raise Exception("Öncelik Düşük, Orta ya da Yüksek olmalı")
        self.__oncelik = deger

    def tamamla(self):
        self.durum = 1

    def geri_al(self):
        self.durum = 0

    def tamamlandi_mi(self):
        return self.durum == 1

    def kalan_gun(self):
        son = datetime.strptime(self.son_tarih, "%d.%m.%Y").date()
        bugun = datetime.now().date()
        return (son - bugun).days

    def gecikti_mi(self):
        if self.tamamlandi_mi():
            return False
        return self.kalan_gun() < 0

    def tur(self):
        return "Normal"


class TekrarliGorev(Gorev):
    def __init__(self, id, kullanici_id, kategori_id, baslik, aciklama, son_tarih, oncelik, durum, tekrar):
        super().__init__(id, kullanici_id, kategori_id, baslik, aciklama, son_tarih, oncelik, durum)
        self.tekrar = tekrar

    @property
    def tekrar(self):
        return self.__tekrar

    @tekrar.setter
    def tekrar(self, deger):
        if deger not in ["Günlük", "Haftalık", "Aylık"]:
            raise Exception("Tekrar Günlük, Haftalık ya da Aylık olmalı")
        self.__tekrar = deger

    def tamamla(self):
        match self.tekrar:
            case "Günlük":
                gun = 1
            case "Haftalık":
                gun = 7
            case _:
                gun = 30

        yeni_tarih = datetime.strptime(self.son_tarih, "%d.%m.%Y") + timedelta(days=gun)
        while yeni_tarih.date() < datetime.now().date():
            yeni_tarih = yeni_tarih + timedelta(days=gun)
        self.son_tarih = yeni_tarih.strftime("%d.%m.%Y")
        self.durum = 0

    def tur(self):
        return f"Tekrarlı ({self.tekrar})"
