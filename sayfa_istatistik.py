from datetime import datetime
import customtkinter as ctk
import tema


class IstatistikSayfasi(ctk.CTkFrame):
    def __init__(self, master, ana):
        super().__init__(master, fg_color="transparent")
        self.ana = ana

        tema.sayfa_basligi(self, "İstatistik").pack(fill="x")
        self.tarih_etiket = tema.etiket(self, "")
        self.tarih_etiket.pack(fill="x")

        self.icerik = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.icerik.pack(fill="both", expand=True, pady=(12, 0))
        for sutun in range(4):
            self.icerik.grid_columnconfigure(sutun, weight=1, uniform="istatistik")

    def yenile(self):
        for parca in self.icerik.winfo_children():
            parca.destroy()
        yonetici = self.ana.gorev_yoneticisi()
        kategoriler = self.ana.kategori_sozlugu()
        self.tarih_etiket.configure(text=tema.uzun_tarih(datetime.now()))

        geciken_liste = yonetici.geciken_gorevler()
        self.sayi_karti(0, "Toplam görev", yonetici.toplam_sayi(), tema.yazi_rengi)
        self.sayi_karti(1, "Tamamlanan", yonetici.tamamlanan_sayi(), tema.yesil)
        self.sayi_karti(2, "Bekleyen", yonetici.bekleyen_sayi(), tema.turuncu)
        self.sayi_karti(3, "Geciken", len(geciken_liste), tema.kirmizi)

        genel = self.kart_ekle(1, 0, 4, "Genel ilerleme")
        yuzde = yonetici.tamamlanma_yuzdesi()
        satir = ctk.CTkFrame(genel, fg_color="transparent")
        satir.pack(fill="x", padx=18, pady=(0, 14))
        buyuk = ctk.CTkLabel(satir, text=f"%{yuzde:.0f}", text_color=tema.yazi_rengi,
                             font=ctk.CTkFont(size=30, weight="bold"))
        buyuk.pack(side="left", padx=(0, 16))
        sag = ctk.CTkFrame(satir, fg_color="transparent")
        sag.pack(side="left", fill="x", expand=True)
        cubuk = ctk.CTkProgressBar(sag, height=12, progress_color=tema.ana_renk, fg_color=tema.ikinci_renk)
        cubuk.set(yuzde / 100)
        cubuk.pack(fill="x", pady=(4, 6))
        bugun = len(yonetici.bugun_bitenler())
        hafta = len(yonetici.bu_hafta_bitenler())
        tema.etiket(sag, f"Bugün teslim: {bugun} görev · Bu hafta teslim: {hafta} görev").pack(fill="x")

        kategori_karti = self.kart_ekle(2, 0, 2, "Kategorilere göre")
        for kategori_id in kategoriler:
            kategori = kategoriler[kategori_id]
            sayi = kategori.gorev_sayisi(yonetici.gorevler)
            oran = yonetici.kategori_ilerlemesi(kategori.id)
            self.cubuk_satiri(kategori_karti, kategori.ad, f"{sayi} görev · %{oran:.0f}", oran / 100,
                              kategori.renk)

        oncelik_karti = self.kart_ekle(2, 2, 2, "Önceliğe göre")
        sayilar = yonetici.oncelik_sayilari()
        toplam = yonetici.toplam_sayi()
        for oncelik in ["Yüksek", "Orta", "Düşük"]:
            sayi = sayilar[oncelik]
            oran = 0
            if toplam > 0:
                oran = sayi / toplam
            self.cubuk_satiri(oncelik_karti, oncelik, f"{sayi} görev", oran, tema.oncelik_renkleri[oncelik])

        geciken_karti = self.kart_ekle(3, 0, 4, "Geciken görevler")
        if len(geciken_liste) == 0:
            tema.etiket(geciken_karti, "Geciken görevin yok, böyle devam!").pack(fill="x", padx=18, pady=(0, 14))
        for gorev in geciken_liste:
            satir = ctk.CTkFrame(geciken_karti, fg_color="transparent")
            satir.pack(fill="x", padx=18, pady=(0, 8))
            isaret = tema.Daire(satir, "!", tema.kirmizi, "white", 24)
            isaret.pack(side="left", padx=(0, 10))
            ctk.CTkLabel(satir, text=gorev.baslik, text_color=tema.yazi_rengi).pack(side="left")
            gecikme = f"{-gorev.kalan_gun()} gün gecikti · {gorev.son_tarih}"
            ctk.CTkLabel(satir, text=gecikme, text_color=tema.kirmizi).pack(side="right")

    def sayi_karti(self, sutun, baslik, sayi, renk):
        kart = ctk.CTkFrame(self.icerik, fg_color=tema.kart_rengi, corner_radius=14)
        kart.grid(row=0, column=sutun, sticky="nsew", padx=(0, 10), pady=(0, 10))
        tema.etiket(kart, baslik).pack(fill="x", padx=18, pady=(14, 0))
        deger = ctk.CTkLabel(kart, text=str(sayi), anchor="w", text_color=renk,
                             font=ctk.CTkFont(size=32, weight="bold"))
        deger.pack(fill="x", padx=18, pady=(0, 12))

    def kart_ekle(self, satir, sutun, kac_sutun, baslik):
        kart = ctk.CTkFrame(self.icerik, fg_color=tema.kart_rengi, corner_radius=14)
        kart.grid(row=satir, column=sutun, columnspan=kac_sutun, sticky="nsew", padx=(0, 10), pady=(0, 10))
        yazi = ctk.CTkLabel(kart, text=baslik, anchor="w", text_color=tema.yazi_rengi,
                            font=ctk.CTkFont(size=15, weight="bold"))
        yazi.pack(fill="x", padx=18, pady=(14, 8))
        return kart

    def cubuk_satiri(self, kart, ad, bilgi, oran, renk):
        satir = ctk.CTkFrame(kart, fg_color="transparent")
        satir.pack(fill="x", padx=18, pady=(0, 12))
        ust = ctk.CTkFrame(satir, fg_color="transparent")
        ust.pack(fill="x")
        ctk.CTkLabel(ust, text=ad, height=20, text_color=tema.yazi_rengi).pack(side="left")
        ctk.CTkLabel(ust, text=bilgi, height=20, text_color=tema.soluk_yazi,
                     font=ctk.CTkFont(size=12)).pack(side="right")
        cubuk = ctk.CTkProgressBar(satir, height=8, progress_color=renk, fg_color=tema.ikinci_renk)
        cubuk.set(oran)
        cubuk.pack(fill="x", pady=(2, 0))
