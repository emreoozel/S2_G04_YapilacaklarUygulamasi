from tkinter import messagebox
import customtkinter as ctk
from gorev import Gorev, TekrarliGorev
from pencere_detay import GorevDetayPenceresi
import tema


class GorevKarti(ctk.CTkFrame):
    def __init__(self, master, sayfa, gorev, secili):
        super().__init__(master, fg_color=tema.kart_rengi, corner_radius=12, border_width=2,
                         border_color=tema.kart_rengi)
        self.sayfa = sayfa
        self.gorev = gorev
        self.secili_yap(secili)

        if gorev.tamamlandi_mi():
            isaret = "✓"
            renk = tema.yesil
            isaret_rengi = "white"
        elif gorev.gecikti_mi():
            isaret = "!"
            renk = tema.kirmizi
            isaret_rengi = "white"
        elif gorev.id in sayfa.hatirlaticili_idler:
            isaret = "◉"
            renk = tema.sari
            isaret_rengi = tema.koyu_sari
        else:
            isaret = "◷"
            renk = tema.sari
            isaret_rengi = tema.koyu_sari

        self.durum_dugme = tema.Daire(self, isaret, renk, isaret_rengi)
        self.durum_dugme.tiklaninca(self.durum_degistir)
        self.durum_dugme.grid(row=0, column=0, rowspan=2, padx=(12, 10), pady=10)

        if gorev.tamamlandi_mi():
            baslik_yazisi = ctk.CTkFont(size=14, overstrike=True)
            baslik_rengi = tema.soluk_yazi
        else:
            baslik_yazisi = ctk.CTkFont(size=14, weight="bold")
            baslik_rengi = tema.yazi_rengi
        self.baslik_etiket = ctk.CTkLabel(self, text=gorev.baslik, height=22, anchor="w",
                                          font=baslik_yazisi, text_color=baslik_rengi)
        self.baslik_etiket.grid(row=0, column=1, sticky="sw", pady=(10, 0))

        kategori_adi = "Kategorisiz"
        if gorev.kategori_id in sayfa.kategoriler:
            kategori_adi = sayfa.kategoriler[gorev.kategori_id].ad
        bilgi = f"{kategori_adi} · {gorev.son_tarih} · "
        bilgi_rengi = tema.soluk_yazi
        if gorev.tamamlandi_mi():
            bilgi = bilgi + "tamamlandı"
        else:
            bilgi = bilgi + tema.kalan_yazisi(gorev.kalan_gun())
            if gorev.gecikti_mi():
                bilgi_rengi = tema.kirmizi
        if isinstance(gorev, TekrarliGorev):
            bilgi = bilgi + f" · {gorev.tekrar.lower()} tekrar"
        if gorev.id in sayfa.hatirlaticili_idler:
            bilgi = bilgi + " · hatırlatıcı var"
        self.bilgi_etiket = ctk.CTkLabel(self, text=bilgi, height=20, anchor="w",
                                         font=ctk.CTkFont(size=12), text_color=bilgi_rengi)
        self.bilgi_etiket.grid(row=1, column=1, sticky="nw", pady=(0, 10))

        oncelik = ctk.CTkLabel(self, text=gorev.oncelik, width=72, height=24, corner_radius=12,
                               fg_color=tema.oncelik_renkleri[gorev.oncelik], text_color="white",
                               font=ctk.CTkFont(size=12))
        oncelik.grid(row=0, column=2, rowspan=2, padx=14)
        self.grid_columnconfigure(1, weight=1)

        for parca in [self, self.baslik_etiket, self.bilgi_etiket, oncelik]:
            parca.bind("<Button-1>", self.tiklandi)
            parca.bind("<Double-Button-1>", self.cift_tiklandi)

    def secili_yap(self, secili):
        if secili:
            self.configure(border_color=tema.ana_renk)
        else:
            self.configure(border_color=tema.kart_rengi)

    def tiklandi(self, event=None):
        self.sayfa.gorev_sec(self.gorev.id)

    def cift_tiklandi(self, event=None):
        self.sayfa.detay_ac(self.gorev.id)

    def durum_degistir(self, event=None):
        self.sayfa.durum_degistir(self.gorev.id)


class GorevSayfasi(ctk.CTkFrame):
    def __init__(self, master, ana):
        super().__init__(master, fg_color="transparent")
        self.ana = ana
        self.secili_id = None
        self.kartlar = []
        self.bos_etiket = None
        self.yonetici = None
        self.kategoriler = {}
        self.kategori_idleri = {}
        self.hatirlaticili_idler = []

        ust = ctk.CTkFrame(self, fg_color="transparent")
        ust.pack(fill="x")
        ust.grid_columnconfigure(0, weight=1)
        tema.sayfa_basligi(ust, "Görevler").grid(row=0, column=0, sticky="w")
        self.ozet_etiket = tema.etiket(ust, "")
        self.ozet_etiket.grid(row=1, column=0, sticky="w")
        tema.ana_dugme(ust, "+  Yeni görev", self.yeni_gorev).grid(row=0, column=1, rowspan=2, sticky="e")

        arac = ctk.CTkFrame(self, fg_color="transparent")
        arac.pack(fill="x", pady=(12, 10))
        self.arama_giris = tema.giris_kutusu(arac, "Görev ara")
        self.arama_giris.pack(side="left", fill="x", expand=True)
        self.arama_giris.bind("<KeyRelease>", self.arama_degisti)
        self.filtre = tema.parcali_secim(arac, ["Tümü", "Bekleyen", "Tamamlanan", "Geciken"],
                                         self.filtre_degisti)
        self.filtre.set("Tümü")
        self.filtre.pack(side="left", padx=(10, 0))

        govde = ctk.CTkFrame(self, fg_color="transparent")
        govde.pack(fill="both", expand=True)
        self.liste = ctk.CTkScrollableFrame(govde, fg_color="transparent")
        self.liste.pack(side="left", fill="both", expand=True)

        form = ctk.CTkFrame(govde, width=300, fg_color=tema.kart_rengi, corner_radius=14)
        form.pack(side="left", fill="y", padx=(12, 0))
        form.pack_propagate(False)

        self.form_baslik = ctk.CTkLabel(form, text="Yeni görev", anchor="w", text_color=tema.yazi_rengi,
                                        font=ctk.CTkFont(size=16, weight="bold"))
        self.form_baslik.pack(fill="x", padx=16, pady=(12, 4))

        tema.etiket(form, "Başlık").pack(fill="x", padx=16)
        self.baslik_giris = tema.giris_kutusu(form, "Örn. Projeyi yetiştir")
        self.baslik_giris.pack(fill="x", padx=16, pady=(0, 6))

        tema.etiket(form, "Açıklama").pack(fill="x", padx=16)
        self.aciklama_kutu = ctk.CTkTextbox(form, height=56, corner_radius=8, border_width=0,
                                            fg_color=tema.kutu_rengi, text_color=tema.yazi_rengi)
        self.aciklama_kutu.pack(fill="x", padx=16, pady=(0, 6))

        tema.etiket(form, "Kategori").pack(fill="x", padx=16)
        self.kategori_secim = tema.secim_kutusu(form, ["Kategori yok"])
        self.kategori_secim.pack(fill="x", padx=16, pady=(0, 6))

        tema.etiket(form, "Son tarih").pack(fill="x", padx=16)
        tarih_satiri = ctk.CTkFrame(form, fg_color="transparent")
        tarih_satiri.pack(fill="x", padx=16, pady=(0, 6))
        self.tarih_giris = tema.giris_kutusu(tarih_satiri, "GG.AA.YYYY")
        self.tarih_giris.pack(side="left", fill="x", expand=True)
        bugun = tema.ikinci_dugme(tarih_satiri, "Bugün", self.bugun_yaz, 64)
        bugun.configure(height=36)
        bugun.pack(side="left", padx=(6, 0))

        tema.etiket(form, "Öncelik").pack(fill="x", padx=16)
        self.oncelik_secim = tema.parcali_secim(form, ["Düşük", "Orta", "Yüksek"])
        self.oncelik_secim.set("Orta")
        self.oncelik_secim.pack(fill="x", padx=16, pady=(0, 6))

        tema.etiket(form, "Tekrar").pack(fill="x", padx=16)
        self.tekrar_secim = tema.secim_kutusu(form, ["Yok", "Günlük", "Haftalık", "Aylık"])
        self.tekrar_secim.pack(fill="x", padx=16, pady=(0, 12))

        tema.ana_dugme(form, "Kaydet", self.kaydet).pack(fill="x", padx=16, pady=(0, 6))
        alt = ctk.CTkFrame(form, fg_color="transparent")
        alt.pack(fill="x", padx=16)
        tema.ikinci_dugme(alt, "Sil", self.sil, 100).pack(side="left", fill="x", expand=True, padx=(0, 3))
        tema.ikinci_dugme(alt, "Temizle", self.formu_temizle, 100).pack(side="left", fill="x",
                                                                        expand=True, padx=(3, 0))

    def yenile(self):
        self.yonetici = self.ana.gorev_yoneticisi()
        self.kategoriler = self.ana.kategori_sozlugu()
        self.hatirlaticili_idler = self.ana.hatirlaticili_gorevler()

        self.kategori_idleri = {}
        adlar = []
        for kategori_id in self.kategoriler:
            kategori = self.kategoriler[kategori_id]
            self.kategori_idleri[kategori.ad] = kategori.id
            adlar.append(kategori.ad)
        if len(adlar) == 0:
            adlar.append("Kategori yok")
        self.kategori_secim.configure(values=adlar)
        if self.kategori_secim.get() not in adlar:
            self.kategori_secim.set(adlar[0])

        toplam = self.yonetici.toplam_sayi()
        bekleyen = self.yonetici.bekleyen_sayi()
        geciken = len(self.yonetici.geciken_gorevler())
        self.ozet_etiket.configure(text=f"{toplam} görev · {bekleyen} bekleyen · {geciken} geciken")
        self.listeyi_goster()

    def listeyi_goster(self):
        for kart in self.kartlar:
            kart.destroy()
        self.kartlar = []
        if self.bos_etiket is not None:
            self.bos_etiket.destroy()
            self.bos_etiket = None

        liste = self.yonetici.duruma_gore_filtrele(self.filtre.get())
        kelime = self.arama_giris.get().strip()
        if kelime != "":
            liste = self.yonetici.basliga_gore_ara(kelime, liste)

        for gorev in liste:
            kart = GorevKarti(self.liste, self, gorev, gorev.id == self.secili_id)
            kart.pack(fill="x", pady=(0, 8), padx=(0, 6))
            self.kartlar.append(kart)

        if len(liste) == 0:
            self.bos_etiket = tema.etiket(self.liste, "Burada gösterilecek görev yok")
            self.bos_etiket.configure(anchor="center")
            self.bos_etiket.pack(fill="x", pady=40)

    def filtre_degisti(self, deger):
        self.listeyi_goster()

    def arama_degisti(self, event=None):
        self.listeyi_goster()

    def gorev_sec(self, gorev_id):
        gorev = self.yonetici.id_ile_bul(gorev_id)
        if gorev is None:
            return
        self.secili_id = gorev_id
        for kart in self.kartlar:
            kart.secili_yap(kart.gorev.id == gorev_id)

        self.form_baslik.configure(text="Görevi düzenle")
        self.baslik_giris.delete(0, "end")
        self.baslik_giris.insert(0, gorev.baslik)
        self.aciklama_kutu.delete("1.0", "end")
        if gorev.aciklama is not None:
            self.aciklama_kutu.insert("1.0", gorev.aciklama)
        for ad in self.kategori_idleri:
            if self.kategori_idleri[ad] == gorev.kategori_id:
                self.kategori_secim.set(ad)
        self.tarih_giris.delete(0, "end")
        self.tarih_giris.insert(0, gorev.son_tarih)
        self.oncelik_secim.set(gorev.oncelik)
        if isinstance(gorev, TekrarliGorev):
            self.tekrar_secim.set(gorev.tekrar)
        else:
            self.tekrar_secim.set("Yok")

    def formu_temizle(self):
        self.secili_id = None
        for kart in self.kartlar:
            kart.secili_yap(False)
        self.form_baslik.configure(text="Yeni görev")
        self.baslik_giris.delete(0, "end")
        self.aciklama_kutu.delete("1.0", "end")
        self.tarih_giris.delete(0, "end")
        self.oncelik_secim.set("Orta")
        self.tekrar_secim.set("Yok")

    def yeni_gorev(self):
        self.formu_temizle()
        self.baslik_giris.focus()

    def bugun_yaz(self):
        self.tarih_giris.delete(0, "end")
        self.tarih_giris.insert(0, tema.bugunun_tarihi())

    def kaydet(self):
        baslik = self.baslik_giris.get().strip()
        aciklama = self.aciklama_kutu.get("1.0", "end").strip()
        kategori_adi = self.kategori_secim.get()
        tarih = self.tarih_giris.get().strip()
        oncelik = self.oncelik_secim.get()
        tekrar = self.tekrar_secim.get()

        if kategori_adi not in self.kategori_idleri:
            messagebox.showwarning("Uyarı", "Önce Kategoriler sayfasından bir kategori ekle")
            return
        kategori_id = self.kategori_idleri[kategori_adi]

        try:
            if tekrar == "Yok":
                gorev = Gorev(self.secili_id, self.ana.kullanici.id, kategori_id, baslik, aciklama,
                              tarih, oncelik, 0)
                tekrar_degeri = None
            else:
                gorev = TekrarliGorev(self.secili_id, self.ana.kullanici.id, kategori_id, baslik,
                                      aciklama, tarih, oncelik, 0, tekrar)
                tekrar_degeri = tekrar

            if self.secili_id is None:
                self.ana.db.gorev_ekle(gorev.kullanici_id, gorev.kategori_id, gorev.baslik,
                                       gorev.aciklama, gorev.son_tarih, gorev.oncelik, tekrar_degeri)
                mesaj = "Görev eklendi"
            else:
                self.ana.db.gorev_guncelle(self.secili_id, gorev.kategori_id, gorev.baslik,
                                           gorev.aciklama, gorev.son_tarih, gorev.oncelik, tekrar_degeri)
                mesaj = "Görev güncellendi"
        except Exception as hata:
            messagebox.showerror("Hata", str(hata))
            return

        messagebox.showinfo("Bilgi", mesaj)
        self.formu_temizle()
        self.yenile()

    def sil(self):
        if self.secili_id is None:
            messagebox.showwarning("Uyarı", "Önce listeden bir görev seç")
            return
        gorev = self.yonetici.id_ile_bul(self.secili_id)
        if gorev is None:
            self.formu_temizle()
            return
        if not messagebox.askyesno("Görevi sil", f"'{gorev.baslik}' silinsin mi?\nHatırlatıcıları da silinecek."):
            return
        try:
            self.ana.db.gorev_sil(self.secili_id)
        except Exception as hata:
            messagebox.showerror("Hata", str(hata))
            return
        self.formu_temizle()
        self.yenile()

    def durum_degistir(self, gorev_id):
        gorev = self.yonetici.id_ile_bul(gorev_id)
        if gorev is None:
            return
        try:
            if gorev.tamamlandi_mi():
                gorev.geri_al()
            else:
                gorev.tamamla()
            self.ana.db.gorev_durum_guncelle(gorev.id, gorev.durum, gorev.son_tarih)
        except Exception as hata:
            messagebox.showerror("Hata", str(hata))
            return
        if isinstance(gorev, TekrarliGorev):
            messagebox.showinfo("Tekrarlı görev", f"Sonraki tarih: {gorev.son_tarih}")
        self.yenile()

    def detay_ac(self, gorev_id):
        gorev = self.yonetici.id_ile_bul(gorev_id)
        if gorev is not None:
            GorevDetayPenceresi(self.ana, self, gorev)
