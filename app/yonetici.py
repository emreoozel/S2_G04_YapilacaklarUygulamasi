from gorev import Gorev, TekrarliGorev


class GorevYoneticisi:
    def __init__(self, satirlar):
        self.gorevler = []
        for satir in satirlar:
            if satir[8] is None or satir[8] == "":
                gorev = Gorev(satir[0], satir[1], satir[2], satir[3], satir[4], satir[5], satir[6], satir[7])
            else:
                gorev = TekrarliGorev(satir[0], satir[1], satir[2], satir[3], satir[4], satir[5], satir[6],
                                      satir[7], satir[8])
            self.gorevler.append(gorev)

    def toplam_sayi(self):
        return len(self.gorevler)

    def tamamlanan_sayi(self):
        sayi = 0
        for gorev in self.gorevler:
            if gorev.tamamlandi_mi():
                sayi = sayi + 1
        return sayi

    def bekleyen_sayi(self):
        return self.toplam_sayi() - self.tamamlanan_sayi()

    def geciken_gorevler(self):
        liste = []
        for gorev in self.gorevler:
            if gorev.gecikti_mi():
                liste.append(gorev)
        return liste

    def tamamlanma_yuzdesi(self):
        if self.toplam_sayi() == 0:
            return 0
        return self.tamamlanan_sayi() / self.toplam_sayi() * 100

    def duruma_gore_filtrele(self, durum):
        liste = []
        for gorev in self.gorevler:
            match durum:
                case "Bekleyen":
                    if not gorev.tamamlandi_mi():
                        liste.append(gorev)
                case "Tamamlanan":
                    if gorev.tamamlandi_mi():
                        liste.append(gorev)
                case "Geciken":
                    if gorev.gecikti_mi():
                        liste.append(gorev)
                case _:
                    liste.append(gorev)
        return liste

    def harfleri_kucult(self, metin):
        return metin.replace("İ", "i").replace("I", "i").replace("ı", "i").lower()

    def basliga_gore_ara(self, kelime, liste):
        kelime = self.harfleri_kucult(kelime.strip())
        sonuc = []
        for gorev in liste:
            if kelime in self.harfleri_kucult(gorev.baslik):
                sonuc.append(gorev)
        return sonuc

    def id_ile_bul(self, gorev_id):
        for gorev in self.gorevler:
            if gorev.id == gorev_id:
                return gorev
        return None

    def kategoriye_gore_filtrele(self, kategori_id):
        liste = []
        for gorev in self.gorevler:
            if gorev.kategori_id == kategori_id:
                liste.append(gorev)
        return liste

    def kategori_ilerlemesi(self, kategori_id):
        liste = self.kategoriye_gore_filtrele(kategori_id)
        if len(liste) == 0:
            return 0
        biten = 0
        for gorev in liste:
            if gorev.tamamlandi_mi():
                biten = biten + 1
        return biten / len(liste) * 100

    def oncelik_sayilari(self):
        sayilar = {"Yüksek": 0, "Orta": 0, "Düşük": 0}
        for gorev in self.gorevler:
            sayilar[gorev.oncelik] = sayilar[gorev.oncelik] + 1
        return sayilar

    def kalan_gune_gore(self, gorev):
        return gorev.kalan_gun()

    def siradaki_gorevler(self):
        liste = self.duruma_gore_filtrele("Bekleyen")
        liste.sort(key=self.kalan_gune_gore)
        return liste

    def bugun_bitenler(self):
        liste = []
        for gorev in self.duruma_gore_filtrele("Bekleyen"):
            if gorev.kalan_gun() == 0:
                liste.append(gorev)
        return liste

    def bu_hafta_bitenler(self):
        liste = []
        for gorev in self.duruma_gore_filtrele("Bekleyen"):
            if 0 <= gorev.kalan_gun() <= 6:
                liste.append(gorev)
        return liste
