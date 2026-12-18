from tkinter import messagebox
import customtkinter as ctk
from kategori import Kategori
import tema


class RenkDugmesi(tema.Daire):
    def __init__(self, master, sayfa, renk):
        super().__init__(master, "", renk, "white")
        self.sayfa = sayfa
        self.renk = renk
        self.tiklaninca(self.tiklandi)

    def tiklandi(self, event=None):
        self.sayfa.renk_sec(self.renk)


class KategoriKarti(ctk.CTkFrame):
    def __init__(self, master, sayfa, kategori, gorev_sayisi, yuzde, secili):
        super().__init__(master, fg_color=tema.kart_rengi, corner_radius=12, border_width=2,
                         border_color=tema.kart_rengi)
        self.sayfa = sayfa
        self.kategori = kategori
        self.secili_yap(secili)

        nokta = ctk.CTkFrame(self, width=14, height=14, corner_radius=7, fg_color=kategori.renk)
        nokta.grid(row=0, column=0, padx=(16, 8), pady=(14, 0))
        ad = ctk.CTkLabel(self, text=kategori.ad, height=24, anchor="w", text_color=tema.yazi_rengi,
                          font=ctk.CTkFont(size=15, weight="bold"))
        ad.grid(row=0, column=1, sticky="w", pady=(14, 0))
        yuzde_etiket = ctk.CTkLabel(self, text=f"%{yuzde:.0f}", height=24, text_color=tema.soluk_yazi)
        yuzde_etiket.grid(row=0, column=2, padx=16, pady=(14, 0))
        bilgi = ctk.CTkLabel(self, text=f"{gorev_sayisi} görev", height=20, anchor="w",
                             text_color=tema.soluk_yazi, font=ctk.CTkFont(size=12))
        bilgi.grid(row=1, column=1, columnspan=2, sticky="w")
        cubuk = ctk.CTkProgressBar(self, height=8, progress_color=kategori.renk, fg_color=tema.ikinci_renk)
        cubuk.set(yuzde / 100)
        cubuk.grid(row=2, column=0, columnspan=3, sticky="ew", padx=16, pady=(6, 16))
        self.grid_columnconfigure(1, weight=1)

        for parca in [self, nokta, ad, yuzde_etiket, bilgi]:
            parca.bind("<Button-1>", self.tiklandi)

    def secili_yap(self, secili):
        if secili:
            self.configure(border_color=tema.ana_renk)
        else:
            self.configure(border_color=tema.kart_rengi)

    def tiklandi(self, event=None):
        self.sayfa.kategori_sec(self.kategori.id)


class KategoriSayfasi(ctk.CTkFrame):
    def __init__(self, master, ana):
        super().__init__(master, fg_color="transparent")
        self.ana = ana
        self.secili_id = None
        self.secili_renk = tema.kategori_renkleri[0]
        self.kartlar = []
        self.renk_dugmeleri = []
        self.kategoriler = {}
        self.yonetici = None

        ust = ctk.CTkFrame(self, fg_color="transparent")
        ust.pack(fill="x")
        tema.sayfa_basligi(ust, "Kategoriler").pack(fill="x")
        self.ozet_etiket = tema.etiket(ust, "")
        self.ozet_etiket.pack(fill="x")

        govde = ctk.CTkFrame(self, fg_color="transparent")
        govde.pack(fill="both", expand=True, pady=(12, 0))
        self.liste = ctk.CTkScrollableFrame(govde, fg_color="transparent")
        self.liste.pack(side="left", fill="both", expand=True)
        self.liste.grid_columnconfigure(0, weight=1, uniform="kart")
        self.liste.grid_columnconfigure(1, weight=1, uniform="kart")

        form = ctk.CTkFrame(govde, width=300, fg_color=tema.kart_rengi, corner_radius=14)
        form.pack(side="left", fill="y", padx=(12, 0))
        form.pack_propagate(False)

        self.form_baslik = ctk.CTkLabel(form, text="Yeni kategori", anchor="w", text_color=tema.yazi_rengi,
                                        font=ctk.CTkFont(size=16, weight="bold"))
        self.form_baslik.pack(fill="x", padx=16, pady=(14, 8))

        tema.etiket(form, "Kategori adı").pack(fill="x", padx=16)
        self.ad_giris = tema.giris_kutusu(form, "Örn. Spor")
        self.ad_giris.pack(fill="x", padx=16, pady=(0, 10))

        tema.etiket(form, "Renk").pack(fill="x", padx=16)
        renkler = ctk.CTkFrame(form, fg_color="transparent")
        renkler.pack(fill="x", padx=16, pady=(2, 16))
        for renk in tema.kategori_renkleri:
            dugme = RenkDugmesi(renkler, self, renk)
            dugme.pack(side="left", padx=(0, 8))
            self.renk_dugmeleri.append(dugme)
        self.renk_sec(self.secili_renk)

        tema.ana_dugme(form, "Kaydet", self.kaydet).pack(fill="x", padx=16, pady=(0, 6))
        alt = ctk.CTkFrame(form, fg_color="transparent")
        alt.pack(fill="x", padx=16)
        tema.ikinci_dugme(alt, "Sil", self.sil, 100).pack(side="left", fill="x", expand=True, padx=(0, 3))
        tema.ikinci_dugme(alt, "Temizle", self.formu_temizle, 100).pack(side="left", fill="x",
                                                                        expand=True, padx=(3, 0))
        not_etiket = tema.etiket(form, "İçinde görev olan kategori silinemez.")
        not_etiket.pack(fill="x", padx=16, pady=(14, 0))

    def yenile(self):
        self.yonetici = self.ana.gorev_yoneticisi()
        self.kategoriler = self.ana.kategori_sozlugu()
        for kart in self.kartlar:
            kart.destroy()
        self.kartlar = []

        sira = 0
        for kategori_id in self.kategoriler:
            kategori = self.kategoriler[kategori_id]
            sayi = kategori.gorev_sayisi(self.yonetici.gorevler)
            yuzde = self.yonetici.kategori_ilerlemesi(kategori.id)
            kart = KategoriKarti(self.liste, self, kategori, sayi, yuzde, kategori.id == self.secili_id)
            kart.grid(row=sira // 2, column=sira % 2, sticky="ew", padx=(0, 8), pady=(0, 8))
            self.kartlar.append(kart)
            sira = sira + 1

        self.ozet_etiket.configure(text=f"{len(self.kategoriler)} kategori · {self.yonetici.toplam_sayi()} görev")

    def renk_sec(self, renk):
        self.secili_renk = renk
        for dugme in self.renk_dugmeleri:
            if dugme.renk == renk:
                dugme.yazi.configure(text="✓")
            else:
                dugme.yazi.configure(text="")

    def kategori_sec(self, kategori_id):
        kategori = self.kategoriler[kategori_id]
        self.secili_id = kategori_id
        for kart in self.kartlar:
            kart.secili_yap(kart.kategori.id == kategori_id)
        self.form_baslik.configure(text="Kategoriyi düzenle")
        self.ad_giris.delete(0, "end")
        self.ad_giris.insert(0, kategori.ad)
        self.renk_sec(kategori.renk)

    def formu_temizle(self):
        self.secili_id = None
        for kart in self.kartlar:
            kart.secili_yap(False)
        self.form_baslik.configure(text="Yeni kategori")
        self.ad_giris.delete(0, "end")
        self.renk_sec(tema.kategori_renkleri[0])

    def kaydet(self):
        try:
            yeni = Kategori(self.secili_id, self.ad_giris.get(), self.secili_renk)
        except Exception as hata:
            messagebox.showerror("Hata", str(hata))
            return

        for kategori_id in self.kategoriler:
            kategori = self.kategoriler[kategori_id]
            if kategori.id != self.secili_id and kategori.ad_ayni_mi(yeni.ad):
                messagebox.showerror("Hata", "Bu isimde bir kategori zaten var")
                return

        try:
            if self.secili_id is None:
                self.ana.db.kategori_ekle(yeni.ad, yeni.renk)
                mesaj = "Kategori eklendi"
            else:
                self.ana.db.kategori_guncelle(self.secili_id, yeni.ad, yeni.renk)
                mesaj = "Kategori güncellendi"
        except Exception as hata:
            messagebox.showerror("Hata", str(hata))
            return

        messagebox.showinfo("Bilgi", mesaj)
        self.formu_temizle()
        self.yenile()

    def sil(self):
        if self.secili_id is None:
            messagebox.showwarning("Uyarı", "Önce bir kategori seç")
            return
        kategori = self.kategoriler[self.secili_id]
        if kategori.gorev_sayisi(self.yonetici.gorevler) > 0:
            messagebox.showwarning("Uyarı", "Bu kategoride görevlerin var.\nÖnce onları taşı ya da sil.")
            return
        if not messagebox.askyesno("Kategoriyi sil", f"'{kategori.ad}' silinsin mi?"):
            return
        try:
            self.ana.db.kategori_sil(self.secili_id)
        except Exception as hata:
            messagebox.showerror("Hata", str(hata))
            return
        self.formu_temizle()
        self.yenile()
