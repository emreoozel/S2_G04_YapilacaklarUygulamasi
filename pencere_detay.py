import customtkinter as ctk
from hatirlatici import Hatirlatici
import tema


class GorevDetayPenceresi(ctk.CTkToplevel):
    def __init__(self, ana, sayfa, gorev):
        super().__init__(ana)
        self.ana = ana
        self.sayfa = sayfa
        self.gorev = gorev

        self.title("Görev detayı")
        self.geometry("460x580")
        self.resizable(False, False)
        self.configure(fg_color=tema.arka_plan)
        self.transient(ana)
        self.after(200, self.grab_set)

        kart = ctk.CTkFrame(self, fg_color=tema.kart_rengi, corner_radius=14)
        kart.pack(fill="both", expand=True, padx=16, pady=16)

        rozetler = ctk.CTkFrame(kart, fg_color="transparent")
        rozetler.pack(fill="x", padx=20, pady=(20, 10))
        kategori_adi = "Kategorisiz"
        kategori_rengi = tema.gri
        if gorev.kategori_id in sayfa.kategoriler:
            kategori_adi = sayfa.kategoriler[gorev.kategori_id].ad
            kategori_rengi = sayfa.kategoriler[gorev.kategori_id].renk
        self.rozet_ekle(rozetler, kategori_adi, kategori_rengi)
        self.rozet_ekle(rozetler, f"{gorev.oncelik} öncelik", tema.oncelik_renkleri[gorev.oncelik])
        if gorev.tamamlandi_mi():
            self.rozet_ekle(rozetler, "Tamamlandı", tema.yesil)
        elif gorev.gecikti_mi():
            self.rozet_ekle(rozetler, "Gecikti", tema.kirmizi)
        else:
            self.rozet_ekle(rozetler, "Bekliyor", "#3F75A0")

        baslik = ctk.CTkLabel(kart, text=gorev.baslik, anchor="w", justify="left", wraplength=380,
                              text_color=tema.yazi_rengi, font=ctk.CTkFont(size=22, weight="bold"))
        baslik.pack(fill="x", padx=20)

        aciklama = gorev.aciklama
        if aciklama is None or aciklama == "":
            aciklama = "Açıklama eklenmemiş"
        aciklama_etiket = ctk.CTkLabel(kart, text=aciklama, anchor="w", justify="left", wraplength=380,
                                       text_color=tema.soluk_yazi, font=ctk.CTkFont(size=13))
        aciklama_etiket.pack(fill="x", padx=20, pady=(4, 14))

        bilgi = ctk.CTkFrame(kart, fg_color=tema.kutu_rengi, corner_radius=10)
        bilgi.pack(fill="x", padx=20)
        bilgi.grid_columnconfigure(1, weight=1)
        if gorev.tamamlandi_mi():
            kalan = "tamamlandı"
        else:
            kalan = tema.kalan_yazisi(gorev.kalan_gun())
        self.bilgi_satiri(bilgi, 0, "Son tarih", f"{gorev.son_tarih} · {kalan}")
        self.bilgi_satiri(bilgi, 1, "Tür", gorev.tur())
        self.bilgi_satiri(bilgi, 2, "Kategori", kategori_adi)

        tema.etiket(kart, "Hatırlatıcılar").pack(fill="x", padx=20, pady=(14, 4))
        satirlar = self.ana.db.gorevin_hatirlaticilari(gorev.id)
        if len(satirlar) == 0:
            bos = ctk.CTkLabel(kart, text="Bu göreve hatırlatıcı eklenmemiş", anchor="w",
                               text_color=tema.yazi_rengi)
            bos.pack(fill="x", padx=20)
        for sira, satir in enumerate(satirlar):
            if sira == 4:
                break
            hatirlatici = Hatirlatici(satir[0], satir[1], satir[2], satir[3], satir[4], satir[5])
            if hatirlatici.aktif == 1:
                durum = "açık"
            else:
                durum = "kapalı"
            satir_etiket = ctk.CTkLabel(kart, text=f"◉  {hatirlatici.ozet()}  ({durum})", anchor="w",
                                        text_color=tema.yazi_rengi)
            satir_etiket.pack(fill="x", padx=20)

        alt = ctk.CTkFrame(kart, fg_color="transparent")
        alt.pack(side="bottom", fill="x", padx=20, pady=20)
        if gorev.tamamlandi_mi():
            yazi = "Geri al"
        else:
            yazi = "Tamamla"
        tema.ana_dugme(alt, yazi, self.tamamla, 120).pack(side="left")
        tema.ikinci_dugme(alt, "Düzenle", self.duzenle, 110).pack(side="left", padx=8)
        tema.ikinci_dugme(alt, "Kapat", self.destroy, 90).pack(side="right")

    def rozet_ekle(self, master, yazi, renk):
        rozet = ctk.CTkLabel(master, text=f"  {yazi}  ", height=26, corner_radius=13, fg_color=renk,
                             text_color="white", font=ctk.CTkFont(size=12))
        rozet.pack(side="left", padx=(0, 6))

    def bilgi_satiri(self, master, satir, baslik, deger):
        sol = ctk.CTkLabel(master, text=baslik, anchor="w", text_color=tema.soluk_yazi)
        sol.grid(row=satir, column=0, sticky="w", padx=(14, 16), pady=4)
        sag = ctk.CTkLabel(master, text=deger, anchor="w", text_color=tema.yazi_rengi,
                           font=ctk.CTkFont(size=13, weight="bold"))
        sag.grid(row=satir, column=1, sticky="w", pady=4)

    def tamamla(self):
        gorev_id = self.gorev.id
        self.destroy()
        self.sayfa.durum_degistir(gorev_id)

    def duzenle(self):
        gorev_id = self.gorev.id
        self.destroy()
        self.sayfa.gorev_sec(gorev_id)
