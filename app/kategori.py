class Kategori:
    def __init__(self, id, ad, renk):
        self.id = id
        self.ad = ad
        self.renk = renk

    @property
    def ad(self):
        return self.__ad

    @ad.setter
    def ad(self, deger):
        kelimeler = []
        for kelime in deger.split():
            ilk = kelime[0].replace("i", "İ").upper()
            kalan = kelime[1:].replace("I", "ı").replace("İ", "i").lower()
            kelimeler.append(ilk + kalan)
        deger = " ".join(kelimeler)
        if deger == "":
            raise Exception("Kategori adı boş olamaz")
        if len(deger) < 2 or len(deger) > 30:
            raise Exception("Kategori adı 2 ile 30 karakter arasında olmalı")
        self.__ad = deger

    @property
    def renk(self):
        return self.__renk

    @renk.setter
    def renk(self, deger):
        if not deger.startswith("#") or len(deger) != 7:
            raise Exception("Renk #RRGGBB şeklinde olmalı")
        self.__renk = deger

    def ad_ayni_mi(self, baska_ad):
        return self.ad.lower() == baska_ad.strip().lower()

    def gorev_sayisi(self, gorev_listesi):
        sayi = 0
        for gorev in gorev_listesi:
            if gorev.kategori_id == self.id:
                sayi = sayi + 1
        return sayi
