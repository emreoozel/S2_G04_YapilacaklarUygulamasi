class Kullanici:
    def __init__(self, id, kullanici_adi, sifre, ad_soyad):
        self.id = id
        self.kullanici_adi = kullanici_adi
        self.ad_soyad = ad_soyad
        self.__sifre = ""
        self.sifre_belirle(sifre)

    @property
    def kullanici_adi(self):
        return self.__kullanici_adi

    @kullanici_adi.setter
    def kullanici_adi(self, deger):
        deger = deger.strip()
        if deger == "":
            raise Exception("Kullanıcı adı boş olamaz")
        if len(deger) < 3:
            raise Exception("Kullanıcı adı en az 3 karakter olmalı")
        if " " in deger:
            raise Exception("Kullanıcı adında boşluk olamaz")
        self.__kullanici_adi = deger

    @property
    def ad_soyad(self):
        return self.__ad_soyad

    @ad_soyad.setter
    def ad_soyad(self, deger):
        deger = deger.strip().title()
        if deger == "":
            raise Exception("Ad soyad boş olamaz")
        self.__ad_soyad = deger

    def sifre_belirle(self, sifre):
        if len(sifre) < 4:
            raise Exception("Şifre en az 4 karakter olmalı")
        self.__sifre = sifre

    def sifre_kontrol(self, girilen):
        return girilen == self.__sifre
