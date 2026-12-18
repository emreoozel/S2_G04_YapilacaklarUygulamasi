import math
import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk
from kullanici import Kullanici
import tema


class GirisPenceresi(ctk.CTk):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.kullanici = None
        self.kayit_modu = False
        self.sifre_acik = False
        self.olcek = self.winfo_fpixels("1i") / 96

        self.title("Yapılacaklar - Giriş")
        self.geometry("420x580")
        self.resizable(False, False)
        self.configure(fg_color=tema.arka_plan)

        self.tuval = tk.Canvas(self, height=int(230 * self.olcek), highlightthickness=0, bd=0)
        self.tuval.pack(fill="x")
        self.tuval.bind("<Configure>", self.ciz)

        self.form = ctk.CTkFrame(self, fg_color="transparent")
        self.form.pack(fill="both", expand=True, padx=48, pady=(4, 20))

        self.ad_soyad_etiket = tema.etiket(self.form, "Ad soyad")
        self.ad_soyad_giris = tema.giris_kutusu(self.form)

        self.kullanici_etiket = tema.etiket(self.form, "Kullanıcı adı")
        self.kullanici_etiket.pack(fill="x")
        self.kullanici_giris = tema.giris_kutusu(self.form)
        self.kullanici_giris.pack(fill="x", pady=(0, 10))

        tema.etiket(self.form, "Şifre").pack(fill="x")
        sifre_satiri = ctk.CTkFrame(self.form, fg_color="transparent")
        sifre_satiri.pack(fill="x", pady=(0, 20))
        self.sifre_giris = tema.giris_kutusu(sifre_satiri)
        self.sifre_giris.configure(show="*")
        self.sifre_giris.pack(side="left", fill="x", expand=True)
        self.goster_dugme = tema.ikinci_dugme(sifre_satiri, "Göster", self.sifre_goster, 70)
        self.goster_dugme.configure(height=36)
        self.goster_dugme.pack(side="left", padx=(6, 0))

        self.ana_dugme = tema.ana_dugme(self.form, "Giriş yap", self.giris_yap)
        self.ana_dugme.configure(height=42)
        self.ana_dugme.pack(fill="x", pady=(0, 8))
        self.ikinci_dugme = tema.ikinci_dugme(self.form, "Kayıt ol", self.mod_degistir)
        self.ikinci_dugme.configure(height=42)
        self.ikinci_dugme.pack(fill="x")

        self.bind("<Return>", self.enter_basildi)
        self.kullanici_giris.focus()

    def ciz(self, event=None):
        self.tuval.delete("all")
        genislik = self.tuval.winfo_width()
        yukseklik = self.tuval.winfo_height()
        if genislik < 50:
            return
        o = self.olcek
        self.tuval.configure(bg=tema.renk_sec(tema.arka_plan))

        yaricap = genislik * 0.95
        orta_x = genislik / 2
        ust = 24 * o
        orta_y = ust + yaricap
        y = int(ust) + 1
        while y < yukseklik:
            fark = orta_y - y
            yarim = math.sqrt(yaricap * yaricap - fark * fark)
            oran = (y - ust) / (yukseklik - ust)
            self.tuval.create_line(orta_x - yarim, y, orta_x + yarim, y, fill=tema.kubbe_rengi(oran))
            y = y + 1

        self.tuval.create_text(orta_x, ust + 50 * o, text="✓", fill="white",
                               font=("Segoe UI", 24, "bold"))
        self.tuval.create_text(orta_x, ust + 92 * o, text="Yapılacaklar", fill="white",
                               font=("Segoe UI", 20, "bold"))
        self.tuval.create_text(orta_x, ust + 124 * o, text="Bugünü planla, hiçbir şeyi kaçırma.",
                               fill=tema.renk_sec(tema.yazi_rengi), font=("Segoe UI", 10))

    def sifre_goster(self):
        if self.sifre_acik:
            self.sifre_giris.configure(show="*")
            self.goster_dugme.configure(text="Göster")
            self.sifre_acik = False
        else:
            self.sifre_giris.configure(show="")
            self.goster_dugme.configure(text="Gizle")
            self.sifre_acik = True

    def mod_degistir(self):
        if self.kayit_modu:
            self.kayit_modu = False
            self.ad_soyad_etiket.pack_forget()
            self.ad_soyad_giris.pack_forget()
            self.ana_dugme.configure(text="Giriş yap", command=self.giris_yap)
            self.ikinci_dugme.configure(text="Kayıt ol")
            self.title("Yapılacaklar - Giriş")
        else:
            self.kayit_modu = True
            self.ad_soyad_etiket.pack(fill="x", before=self.kullanici_etiket)
            self.ad_soyad_giris.pack(fill="x", pady=(0, 10), before=self.kullanici_etiket)
            self.ana_dugme.configure(text="Hesap oluştur", command=self.kayit_ol)
            self.ikinci_dugme.configure(text="Girişe dön")
            self.title("Yapılacaklar - Kayıt")
            self.ad_soyad_giris.focus()

    def enter_basildi(self, event):
        if self.kayit_modu:
            self.kayit_ol()
        else:
            self.giris_yap()

    def giris_yap(self):
        ad = self.kullanici_giris.get().strip()
        sifre = self.sifre_giris.get()
        if ad == "" or sifre == "":
            messagebox.showwarning("Uyarı", "Kullanıcı adı ve şifre boş olamaz")
            return

        satir = self.db.kullanici_bul(ad)
        if satir is None:
            messagebox.showerror("Hata", "Böyle bir kullanıcı bulunamadı")
            return

        try:
            kullanici = Kullanici(satir[0], satir[1], satir[2], satir[3])
        except Exception as hata:
            messagebox.showerror("Hata", str(hata))
            return

        if not kullanici.sifre_kontrol(sifre):
            messagebox.showerror("Hata", "Şifre yanlış")
            return

        self.kullanici = kullanici
        self.destroy()

    def kayit_ol(self):
        ad_soyad = self.ad_soyad_giris.get().strip().title()
        ad = self.kullanici_giris.get().strip()
        sifre = self.sifre_giris.get()
        if ad_soyad == "":
            messagebox.showwarning("Uyarı", "Ad soyad boş olamaz")
            return

        try:
            yeni = Kullanici(None, ad, sifre, ad_soyad)
            if self.db.kullanici_bul(yeni.kullanici_adi) is not None:
                messagebox.showerror("Hata", "Bu kullanıcı adı alınmış")
                return
            self.db.kullanici_ekle(yeni.kullanici_adi, sifre, yeni.ad_soyad)
        except Exception as hata:
            messagebox.showerror("Hata", str(hata))
            return

        messagebox.showinfo("Bilgi", "Hesabın oluşturuldu, şimdi giriş yapabilirsin")
        self.mod_degistir()
