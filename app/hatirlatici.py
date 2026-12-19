from datetime import datetime


class Hatirlatici:
    def __init__(self, id, gorev_id, tarih, saat, mesaj, aktif):
        self.id = id
        self.gorev_id = gorev_id
        self.tarih = tarih
        self.saat = saat
        self.mesaj = mesaj
        self.aktif = aktif

    @property
    def tarih(self):
        return self.__tarih

    @tarih.setter
    def tarih(self, deger):
        try:
            tarih = datetime.strptime(deger.strip(), "%d.%m.%Y")
        except ValueError:
            raise Exception("Tarih GG.AA.YYYY şeklinde olmalı (örn. 20.12.2026)")
        self.__tarih = tarih.strftime("%d.%m.%Y")

    @property
    def saat(self):
        return self.__saat

    @saat.setter
    def saat(self, deger):
        parcalar = deger.strip().split(":")
        if len(parcalar) != 2 or not parcalar[0].isdigit() or not parcalar[1].isdigit():
            raise Exception("Saat SS:DD şeklinde olmalı (örn. 14:30)")
        saat = int(parcalar[0])
        dakika = int(parcalar[1])
        if not 0 <= saat <= 23:
            raise Exception("Saat 0 ile 23 arasında olmalı")
        if not 0 <= dakika <= 59:
            raise Exception("Dakika 0 ile 59 arasında olmalı")
        self.__saat = f"{saat:02d}:{dakika:02d}"

    @property
    def mesaj(self):
        return self.__mesaj

    @mesaj.setter
    def mesaj(self, deger):
        if deger is None:
            deger = ""
        self.__mesaj = deger.strip()

    def zamani_geldi_mi(self):
        if self.aktif == 0:
            return False
        zaman = datetime.strptime(self.tarih + " " + self.saat, "%d.%m.%Y %H:%M")
        return zaman <= datetime.now()

    def kapat(self):
        self.aktif = 0

    def ozet(self):
        if self.mesaj == "":
            return f"{self.tarih} {self.saat}"
        return f"{self.tarih} {self.saat} - {self.mesaj}"
