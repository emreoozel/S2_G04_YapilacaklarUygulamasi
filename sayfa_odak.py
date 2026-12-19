import math
import tkinter as tk
from datetime import datetime, timedelta
from tkinter import messagebox
import customtkinter as ctk
from gorev import TekrarliGorev
import tema


class OdakSayfasi(ctk.CTkFrame):
    def __init__(self, master, ana):
        super().__init__(master, fg_color="transparent")
        self.ana = ana
        self.yonetici = None
        self.kategoriler = {}
        self.hatirlaticili_idler = []
        self.siradakiler = []
        self.sira = 0
        self.olcek = self.winfo_fpixels("1i") / 96
        self.ust = 0
        self.yukseklik = 1

        ust_kisim = ctk.CTkFrame(self, fg_color="transparent")
        ust_kisim.pack(fill="x")
        ust_kisim.grid_columnconfigure(0, weight=1)
        self.selam_etiket = tema.sayfa_basligi(ust_kisim, "")
        self.selam_etiket.grid(row=0, column=0, sticky="w")
        self.ozet_etiket = tema.etiket(ust_kisim, "")
        self.ozet_etiket.grid(row=1, column=0, sticky="w")
        yeni = tema.ana_dugme(ust_kisim, "+  Yeni görev", self.ana.yeni_gorev)
        yeni.grid(row=0, column=1, rowspan=2, sticky="e")

        self.tuval = tk.Canvas(self, highlightthickness=0, bd=0)
        self.tuval.pack(fill="both", expand=True, pady=(4, 0))
        self.tuval.bind("<Configure>", self.ciz)

        self.yapildi_dugme = tema.ana_dugme(self.tuval, "Yapıldı", self.yapildi, 104)
        self.duzenle_dugme = tema.ikinci_dugme(self.tuval, "Düzenle", self.duzenle, 104)
        self.sil_dugme = tema.ikinci_dugme(self.tuval, "Sil", self.sil, 64)
        self.yeni_dugme = tema.ana_dugme(self.tuval, "+  Görev ekle", self.ana.yeni_gorev)
        self.onceki_dugme = self.ok_dugmesi("‹", self.onceki)
        self.sonraki_dugme = self.ok_dugmesi("›", self.sonraki)

        tema.etiket(self, "Sıradaki").pack(fill="x", pady=(6, 4))
        self.siradaki_cerceve = ctk.CTkFrame(self, fg_color="transparent")
        self.siradaki_cerceve.pack(fill="x")
        for sutun in range(3):
            self.siradaki_cerceve.grid_columnconfigure(sutun, weight=1, uniform="siradaki")

    def ok_dugmesi(self, yazi, komut):
        return ctk.CTkButton(self.tuval, text=yazi, command=komut, width=40, height=40,
                             corner_radius=20, fg_color=tema.kart_rengi,
                             hover_color=tema.ikinci_renk, text_color=tema.yazi_rengi,
                             font=ctk.CTkFont(size=22))

    def yenile(self):
        self.yonetici = self.ana.gorev_yoneticisi()
        self.kategoriler = self.ana.kategori_sozlugu()
        self.hatirlaticili_idler = self.ana.hatirlaticili_gorevler()
        self.siradakiler = self.yonetici.siradaki_gorevler()
        if self.sira >= len(self.siradakiler):
            self.sira = 0

        saat = datetime.now().hour
        if saat < 12:
            selam = "Günaydın"
        elif saat < 18:
            selam = "İyi günler"
        else:
            selam = "İyi akşamlar"
        ilk_ad = self.ana.kullanici.ad_soyad.split()[0]
        self.selam_etiket.configure(text=f"{selam}, {ilk_ad}")

        bekleyen = self.yonetici.bekleyen_sayi()
        geciken = len(self.yonetici.geciken_gorevler())
        bugun = tema.uzun_tarih(datetime.now())
        self.ozet_etiket.configure(text=f"{bugun} · {bekleyen} bekleyen, {geciken} geciken görev")

        self.siradakileri_goster()
        self.ciz()

    def odak_gorevi(self):
        if len(self.siradakiler) == 0:
            return None
        return self.siradakiler[self.sira]

    def renk_bul(self, y):
        oran = (y - self.ust) / (self.yukseklik - self.ust)
        return tema.kubbe_rengi(oran)

    def cizgi_rengi(self, y):
        if ctk.get_appearance_mode() == "Dark":
            return tema.renk_karistir(self.renk_bul(y), "#FFFFFF", 0.1)
        return tema.renk_karistir(self.renk_bul(y), "#FFFFFF", 0.22)

    def ciz(self, event=None):
        self.tuval.delete("all")
        genislik = self.tuval.winfo_width()
        yukseklik = self.tuval.winfo_height()
        if genislik < 100 or yukseklik < 100 or self.yonetici is None:
            return
        o = self.olcek
        self.tuval.configure(bg=tema.renk_sec(tema.arka_plan))

        ust = 46 * o
        yaricap = genislik * 0.96
        sinir = (yukseklik - ust - 270 * o) / 0.18
        if yaricap > sinir:
            yaricap = sinir
        if yaricap < genislik * 0.5:
            yaricap = genislik * 0.5
        orta_x = genislik / 2
        orta_y = ust + yaricap
        yol = yaricap * 0.82
        self.ust = ust
        self.yukseklik = yukseklik

        self.kubbe_ciz(orta_x, orta_y, yaricap)
        self.cizgileri_ciz(orta_x, orta_y, yaricap)
        self.gunleri_yaz(orta_x, orta_y, yaricap)
        self.yolu_ciz(orta_x, orta_y, yol)
        self.ikonlari_ciz(orta_x, orta_y, yol)
        self.ortayi_yaz(orta_x, orta_y - yol, genislik)

    def kubbe_ciz(self, orta_x, orta_y, yaricap):
        y = int(self.ust) + 1
        while y < self.yukseklik:
            fark = orta_y - y
            yarim = math.sqrt(yaricap * yaricap - fark * fark)
            self.tuval.create_line(orta_x - yarim, y, orta_x + yarim, y, fill=self.renk_bul(y))
            y = y + 1

    def cizgileri_ciz(self, orta_x, orta_y, yaricap):
        for oran in [0.2, 0.4, 0.6, 0.8]:
            yatay = yaricap * oran
            eski_sol = orta_x
            eski_sag = orta_x
            eski_y = orta_y - yaricap
            aci = 0.0
            while aci < 3:
                aci = aci + 0.015
                y = orta_y - yaricap * math.cos(aci)
                if y > self.yukseklik:
                    break
                fark = yatay * math.sin(aci)
                renk = self.cizgi_rengi(y)
                self.tuval.create_line(eski_sol, eski_y, orta_x - fark, y, fill=renk)
                self.tuval.create_line(eski_sag, eski_y, orta_x + fark, y, fill=renk)
                eski_sol = orta_x - fark
                eski_sag = orta_x + fark
                eski_y = y

        for oran in [0.14, 0.32]:
            y = self.ust + yaricap * oran
            if y < self.yukseklik:
                fark = orta_y - y
                yarim = math.sqrt(yaricap * yaricap - fark * fark)
                self.tuval.create_line(orta_x - yarim, y, orta_x + yarim, y, fill=self.cizgi_rengi(y))

    def gunleri_yaz(self, orta_x, orta_y, yaricap):
        o = self.olcek
        bugun = datetime.now()
        uzaklik = yaricap + 16 * o
        for gun in range(-4, 5):
            aci = math.radians(gun * 7)
            x = orta_x + uzaklik * math.sin(aci)
            y = orta_y - uzaklik * math.cos(aci)
            tarih = bugun + timedelta(days=gun)
            if gun == 0:
                ad = "Bugün"
                ad_rengi = tema.renk_sec(tema.yazi_rengi)
                ad_yazisi = ("Segoe UI", 9, "bold")
            else:
                ad = tema.kisa_gun_adlari[tarih.weekday()]
                ad_rengi = tema.renk_sec(tema.soluk_yazi)
                ad_yazisi = ("Segoe UI", 9)
            self.tuval.create_text(x, y - 15 * o, text=ad, fill=ad_rengi, font=ad_yazisi)
            self.tuval.create_text(x, y, text=str(tarih.day), fill=tema.renk_sec(tema.yazi_rengi),
                                   font=("Segoe UI", 11, "bold"))

    def yolu_ciz(self, orta_x, orta_y, yol):
        aci = 40.0
        while aci < 140:
            y = orta_y - yol * math.sin(math.radians(aci))
            if ctk.get_appearance_mode() == "Dark":
                renk = tema.renk_karistir(self.renk_bul(y), "#FFFFFF", 0.35)
            else:
                renk = tema.renk_karistir(self.renk_bul(y), "#0E1E2B", 0.45)
            self.tuval.create_arc(orta_x - yol, orta_y - yol, orta_x + yol, orta_y + yol,
                                  start=aci, extent=0.7, style="arc", outline=renk, width=2)
            aci = aci + 1.5

    def ikonlari_ciz(self, orta_x, orta_y, yol):
        o = self.olcek
        bugun_y = orta_y - yol
        self.tuval.create_oval(orta_x - 7 * o, bugun_y - 7 * o, orta_x + 7 * o, bugun_y + 7 * o,
                               fill="white", outline="")
        self.tuval.create_oval(orta_x - 3.5 * o, bugun_y - 3.5 * o, orta_x + 3.5 * o,
                               bugun_y + 3.5 * o, fill=tema.renk_sec(tema.ana_renk), outline="")

        odak = self.odak_gorevi()
        odak_yeri = None
        sayaclar = {}
        for gorev in self.yonetici.gorevler:
            gun = gorev.kalan_gun()
            if gun < -4 or gun > 4:
                continue
            if gun in sayaclar:
                sayaclar[gun] = sayaclar[gun] + 1
            else:
                sayaclar[gun] = 0
            if sayaclar[gun] > 2:
                continue

            mesafe = yol + sayaclar[gun] * 32 * o
            aci = math.radians(gun * 7)
            x = orta_x + mesafe * math.sin(aci)
            y = orta_y - mesafe * math.cos(aci)
            if odak is not None and gorev.id == odak.id:
                odak_yeri = [x, y]
            elif gorev.tamamlandi_mi():
                self.tik_ciz(x, y)
            elif gorev.gecikti_mi():
                self.unlem_ciz(x, y)
            elif gorev.id in self.hatirlaticili_idler:
                self.zil_ciz(x, y)
            else:
                self.saat_ciz(x, y)

        if odak_yeri is not None:
            self.alarm_ciz(odak_yeri[0], odak_yeri[1])

    def saat_ciz(self, x, y):
        s = self.olcek
        self.tuval.create_oval(x - 14 * s, y - 14 * s, x + 14 * s, y + 14 * s, fill=tema.sari,
                               outline="white", width=2)
        self.tuval.create_oval(x - 9 * s, y - 9 * s, x + 9 * s, y + 9 * s, fill="white", outline="")
        self.tuval.create_line(x, y, x, y - 6 * s, fill="#3A3A3A", width=2, capstyle="round")
        self.tuval.create_line(x, y, x + 4 * s, y + 2 * s, fill="#3A3A3A", width=2, capstyle="round")

    def alarm_ciz(self, x, y):
        s = self.olcek
        parlak = tema.renk_karistir(self.renk_bul(y), "#FFFFFF", 0.25)
        kirmizi = "#C8413B"
        self.tuval.create_oval(x - 32 * s, y - 32 * s, x + 32 * s, y + 32 * s, fill=parlak, outline="")
        self.tuval.create_oval(x - 18 * s, y - 23 * s, x - 5 * s, y - 10 * s, fill=kirmizi, outline="")
        self.tuval.create_oval(x + 5 * s, y - 23 * s, x + 18 * s, y - 10 * s, fill=kirmizi, outline="")
        self.tuval.create_line(x - 10 * s, y + 16 * s, x - 14 * s, y + 23 * s, fill=kirmizi, width=3,
                               capstyle="round")
        self.tuval.create_line(x + 10 * s, y + 16 * s, x + 14 * s, y + 23 * s, fill=kirmizi, width=3,
                               capstyle="round")
        self.tuval.create_oval(x - 19 * s, y - 19 * s, x + 19 * s, y + 19 * s, fill="#E05A4F",
                               outline="white", width=2)
        self.tuval.create_oval(x - 13 * s, y - 13 * s, x + 13 * s, y + 13 * s, fill="white", outline="")
        self.tuval.create_line(x, y, x, y - 8 * s, fill="#2B2B2B", width=2, capstyle="round")
        self.tuval.create_line(x, y, x + 6 * s, y + 3 * s, fill="#2B2B2B", width=2, capstyle="round")
        self.tuval.create_oval(x - 2 * s, y - 2 * s, x + 2 * s, y + 2 * s, fill="#2B2B2B", outline="")

    def zil_ciz(self, x, y):
        s = self.olcek
        renk = "#F0A93B"
        koyu = "#C77F1E"
        self.tuval.create_oval(x - 3 * s, y - 17 * s, x + 3 * s, y - 11 * s, fill=koyu, outline="")
        self.tuval.create_oval(x - 10 * s, y - 14 * s, x + 10 * s, y + 4 * s, fill=renk, outline="")
        self.tuval.create_rectangle(x - 10 * s, y - 4 * s, x + 10 * s, y + 6 * s, fill=renk, outline="")
        self.tuval.create_polygon(x - 10 * s, y + 3 * s, x + 10 * s, y + 3 * s, x + 15 * s, y + 10 * s,
                                  x - 15 * s, y + 10 * s, fill=renk, outline="")
        self.tuval.create_oval(x - 3.5 * s, y + 9 * s, x + 3.5 * s, y + 16 * s, fill=koyu, outline="")

    def tik_ciz(self, x, y):
        s = self.olcek
        self.tuval.create_oval(x - 11 * s, y - 11 * s, x + 11 * s, y + 11 * s, fill=tema.yesil,
                               outline="white", width=2)
        self.tuval.create_line(x - 5 * s, y, x - 1 * s, y + 4 * s, x + 5 * s, y - 4 * s, fill="white",
                               width=2, capstyle="round", joinstyle="round")

    def unlem_ciz(self, x, y):
        s = self.olcek
        self.tuval.create_oval(x - 12 * s, y - 12 * s, x + 12 * s, y + 12 * s, fill="#E05A4F",
                               outline="white", width=2)
        self.tuval.create_text(x, y, text="!", fill="white", font=("Segoe UI", 11, "bold"))

    def ortayi_yaz(self, orta_x, yol_ust, genislik):
        o = self.olcek
        yazi = tema.renk_sec(tema.yazi_rengi)
        soluk = tema.renk_sec(tema.soluk_yazi)
        y = yol_ust + 84 * o
        odak = self.odak_gorevi()

        if odak is None:
            self.tuval.create_text(orta_x, y + 20 * o, text="Bekleyen görevin yok", fill=yazi,
                                   font=("Segoe UI", 24, "bold"))
            self.tuval.create_text(orta_x, y + 58 * o, text="Yeni bir görev ekleyerek başlayabilirsin.",
                                   fill=yazi, font=("Segoe UI", 12))
            x = orta_x - self.yeni_dugme.winfo_reqwidth() / 2
            self.dugme_yerlestir(self.yeni_dugme, x, y + 84 * o)
            return

        ust_yazi = f"{tema.kalan_yazisi(odak.kalan_gun())} · {tema.kisa_tarih(odak.son_tarih)}"
        self.tuval.create_text(orta_x, y, text=ust_yazi, fill=yazi, font=("Segoe UI", 11, "bold"))

        baslik = odak.baslik
        if len(baslik) > 30:
            baslik = baslik[:30] + "..."
        self.tuval.create_text(orta_x, y + 40 * o, text=baslik, fill=yazi, font=("Segoe UI", 26, "bold"))

        aciklama = odak.aciklama
        if aciklama is None or aciklama == "":
            aciklama = "Açıklama eklenmemiş"
        if len(aciklama) > 70:
            aciklama = aciklama[:70] + "..."
        self.tuval.create_text(orta_x, y + 76 * o, text=aciklama, fill=yazi, font=("Segoe UI", 12))

        dugmeler = [self.yapildi_dugme, self.duzenle_dugme, self.sil_dugme]
        toplam = 0
        for dugme in dugmeler:
            toplam = toplam + dugme.winfo_reqwidth() + 10 * o
        x = orta_x - (toplam - 10 * o) / 2
        for dugme in dugmeler:
            self.dugme_yerlestir(dugme, x, y + 100 * o)
            x = x + dugme.winfo_reqwidth() + 10 * o

        if len(self.siradakiler) > 1:
            ok_y = y + 40 * o - self.onceki_dugme.winfo_reqheight() / 2
            self.dugme_yerlestir(self.onceki_dugme, orta_x - genislik * 0.3, ok_y)
            sag_x = orta_x + genislik * 0.3 - self.sonraki_dugme.winfo_reqwidth()
            self.dugme_yerlestir(self.sonraki_dugme, sag_x, ok_y)

        kategori_adi = "Kategorisiz"
        if odak.kategori_id in self.kategoriler:
            kategori_adi = self.kategoriler[odak.kategori_id].ad
        alt_yazi = f"{self.sira + 1} / {len(self.siradakiler)} · {kategori_adi} · {odak.oncelik} öncelik"
        self.tuval.create_text(orta_x, y + 162 * o, text=alt_yazi, fill=soluk, font=("Segoe UI", 9))

    def dugme_yerlestir(self, dugme, x, y):
        orta = y + dugme.winfo_reqheight() / 2
        dugme.configure(bg_color=self.renk_bul(orta))
        self.tuval.create_window(x, y, window=dugme, anchor="nw")

    def siradakileri_goster(self):
        for parca in self.siradaki_cerceve.winfo_children():
            parca.destroy()
        sutun = 0
        for i in range(len(self.siradakiler)):
            if i == self.sira:
                continue
            if sutun == 3:
                break
            self.kucuk_kart(self.siradakiler[i], sutun)
            sutun = sutun + 1
        if sutun == 0:
            bos = tema.etiket(self.siradaki_cerceve, "Sırada başka görev yok")
            bos.grid(row=0, column=0, sticky="w")

    def kucuk_kart(self, gorev, sutun):
        kart = ctk.CTkFrame(self.siradaki_cerceve, fg_color=tema.kart_rengi, corner_radius=12)
        kart.grid(row=0, column=sutun, sticky="ew", padx=(0, 10))
        if gorev.gecikti_mi():
            isaret = "!"
            renk = tema.kirmizi
            isaret_rengi = "white"
            alt_rengi = tema.kirmizi
        elif gorev.id in self.hatirlaticili_idler:
            isaret = "◉"
            renk = tema.sari
            isaret_rengi = tema.koyu_sari
            alt_rengi = tema.soluk_yazi
        else:
            isaret = "◷"
            renk = tema.sari
            isaret_rengi = tema.koyu_sari
            alt_rengi = tema.soluk_yazi

        ikon = tema.Daire(kart, isaret, renk, isaret_rengi)
        ikon.grid(row=0, column=0, rowspan=2, padx=12, pady=10)

        baslik = gorev.baslik
        if len(baslik) > 22:
            baslik = baslik[:22] + "..."
        ust = ctk.CTkLabel(kart, text=baslik, height=20, text_color=tema.yazi_rengi, anchor="w",
                           font=ctk.CTkFont(size=13, weight="bold"))
        ust.grid(row=0, column=1, sticky="sw", pady=(10, 0))
        alt = ctk.CTkLabel(kart, text=tema.kalan_yazisi(gorev.kalan_gun()), height=20,
                           text_color=alt_rengi, anchor="w", font=ctk.CTkFont(size=12))
        alt.grid(row=1, column=1, sticky="nw", pady=(0, 10))

    def onceki(self):
        if len(self.siradakiler) == 0:
            return
        self.sira = (self.sira - 1) % len(self.siradakiler)
        self.siradakileri_goster()
        self.ciz()

    def sonraki(self):
        if len(self.siradakiler) == 0:
            return
        self.sira = (self.sira + 1) % len(self.siradakiler)
        self.siradakileri_goster()
        self.ciz()

    def yapildi(self):
        gorev = self.odak_gorevi()
        if gorev is None:
            return
        try:
            gorev.tamamla()
            self.ana.db.gorev_durum_guncelle(gorev.id, gorev.durum, gorev.son_tarih)
        except Exception as hata:
            messagebox.showerror("Hata", str(hata))
            return
        if isinstance(gorev, TekrarliGorev):
            messagebox.showinfo("Tekrarlı görev", f"Sonraki tarih: {gorev.son_tarih}")
        self.yenile()

    def duzenle(self):
        gorev = self.odak_gorevi()
        if gorev is not None:
            self.ana.gorev_duzenle(gorev.id)

    def sil(self):
        gorev = self.odak_gorevi()
        if gorev is None:
            return
        if not messagebox.askyesno("Görevi sil", f"'{gorev.baslik}' silinsin mi?"):
            return
        try:
            self.ana.db.gorev_sil(gorev.id)
        except Exception as hata:
            messagebox.showerror("Hata", str(hata))
            return
        self.yenile()
