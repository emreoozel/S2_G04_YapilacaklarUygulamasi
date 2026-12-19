from tkinter import messagebox
import customtkinter as ctk
from kategori import Kategori
from hatirlatici import Hatirlatici
from yonetici import GorevYoneticisi
from sayfa_odak import OdakSayfasi
from sayfa_gorevler import GorevSayfasi
from sayfa_kategoriler import KategoriSayfasi
from sayfa_hatirlaticilar import HatirlaticiSayfasi
from sayfa_istatistik import IstatistikSayfasi
import tema


class MenuDugmesi(ctk.CTkButton):
    def __init__(self, master, ana, sayfa_adi, yazi):
        super().__init__(master, text=yazi, width=70, height=58, corner_radius=12,
                         fg_color="transparent", hover_color=tema.ikinci_renk,
                         text_color=tema.soluk_yazi, font=ctk.CTkFont(size=12),
                         command=self.tiklandi)
        self.ana = ana
        self.sayfa_adi = sayfa_adi

    def tiklandi(self):
        self.ana.sayfa_ac(self.sayfa_adi)

    def secili_yap(self, secili):
        if secili:
            self.configure(fg_color=tema.ana_renk, hover_color=tema.ana_renk, text_color="white")
        else:
            self.configure(fg_color="transparent", hover_color=tema.ikinci_renk,
                           text_color=tema.soluk_yazi)


class AnaPencere(ctk.CTk):
    def __init__(self, db, kullanici):
        super().__init__()
        self.db = db
        self.kullanici = kullanici
        self.cikis_yapildi = False
        self.aktif_sayfa = None

        self.title("Yapılacaklar")
        self.geometry("1200x780")
        self.minsize(1050, 700)
        self.configure(fg_color=tema.arka_plan)

        menu = ctk.CTkFrame(self, width=94, corner_radius=0, fg_color=tema.menu_rengi)
        menu.pack(side="left", fill="y")
        menu.pack_propagate(False)

        logo = ctk.CTkLabel(menu, text="✓", width=46, height=46, corner_radius=12,
                            fg_color=tema.ana_renk, text_color="white",
                            font=ctk.CTkFont(size=22, weight="bold"))
        logo.pack(pady=(18, 20))

        self.menu_dugmeleri = {}
        self.menu_dugmesi_ekle(menu, "odak", "◎\nOdak")
        self.menu_dugmesi_ekle(menu, "gorevler", "☰\nGörevler")
        self.menu_dugmesi_ekle(menu, "kategoriler", "▦\nKategori")
        self.menu_dugmesi_ekle(menu, "hatirlaticilar", "◉\nHatırlatıcı")
        self.menu_dugmesi_ekle(menu, "istatistik", "▤\nİstatistik")

        cikis = ctk.CTkButton(menu, text="⇦\nÇıkış", width=70, height=58, corner_radius=12,
                              fg_color="transparent", hover_color=tema.ikinci_renk,
                              text_color=tema.soluk_yazi, font=ctk.CTkFont(size=12),
                              command=self.cikis_yap)
        cikis.pack(side="bottom", pady=(4, 18))
        if ctk.get_appearance_mode() == "Dark":
            mod_yazisi = "☀\nAçık"
        else:
            mod_yazisi = "☾\nKoyu"
        self.mod_dugmesi = ctk.CTkButton(menu, text=mod_yazisi, width=70, height=58,
                                         corner_radius=12, fg_color="transparent",
                                         hover_color=tema.ikinci_renk, text_color=tema.soluk_yazi,
                                         font=ctk.CTkFont(size=12), command=self.mod_degistir)
        self.mod_dugmesi.pack(side="bottom", pady=4)

        self.icerik = ctk.CTkFrame(self, fg_color="transparent")
        self.icerik.pack(side="left", fill="both", expand=True, padx=24, pady=18)

        self.sayfalar = {}
        self.sayfalar["odak"] = OdakSayfasi(self.icerik, self)
        self.sayfalar["gorevler"] = GorevSayfasi(self.icerik, self)
        self.sayfalar["kategoriler"] = KategoriSayfasi(self.icerik, self)
        self.sayfalar["hatirlaticilar"] = HatirlaticiSayfasi(self.icerik, self)
        self.sayfalar["istatistik"] = IstatistikSayfasi(self.icerik, self)

        self.gosterilenler = []
        self.kontrol_id = None
        self.sayfa_ac("odak")
        self.after(600, self.hatirlatici_kontrol)

    def menu_dugmesi_ekle(self, menu, sayfa_adi, yazi):
        dugme = MenuDugmesi(menu, self, sayfa_adi, yazi)
        dugme.pack(pady=3)
        self.menu_dugmeleri[sayfa_adi] = dugme

    def sayfa_ac(self, sayfa_adi):
        if self.aktif_sayfa is not None:
            self.aktif_sayfa.pack_forget()
        for ad in self.menu_dugmeleri:
            self.menu_dugmeleri[ad].secili_yap(ad == sayfa_adi)
        self.aktif_sayfa = self.sayfalar[sayfa_adi]
        self.aktif_sayfa.pack(fill="both", expand=True)
        self.aktif_sayfa.yenile()

    def gorev_yoneticisi(self):
        satirlar = self.db.gorevleri_listele(self.kullanici.id)
        return GorevYoneticisi(satirlar)

    def kategori_sozlugu(self):
        sozluk = {}
        for satir in self.db.kategorileri_listele():
            sozluk[satir[0]] = Kategori(satir[0], satir[1], satir[2])
        return sozluk

    def hatirlatici_listesi(self):
        liste = []
        for satir in self.db.hatirlaticilari_listele(self.kullanici.id):
            liste.append(Hatirlatici(satir[0], satir[1], satir[2], satir[3], satir[4], satir[5]))
        return liste

    def hatirlaticili_gorevler(self):
        idler = []
        for hatirlatici in self.hatirlatici_listesi():
            if hatirlatici.aktif == 1:
                idler.append(hatirlatici.gorev_id)
        return idler

    def yeni_gorev(self):
        self.sayfa_ac("gorevler")
        self.sayfalar["gorevler"].yeni_gorev()

    def gorev_duzenle(self, gorev_id):
        gorev_sayfasi = self.sayfalar["gorevler"]
        gorev_sayfasi.filtre.set("Tümü")
        self.sayfa_ac("gorevler")
        gorev_sayfasi.gorev_sec(gorev_id)

    def hatirlatici_kontrol(self):
        yonetici = self.gorev_yoneticisi()
        metin = ""
        sayi = 0
        for hatirlatici in self.hatirlatici_listesi():
            if hatirlatici.id in self.gosterilenler:
                continue
            if hatirlatici.zamani_geldi_mi():
                self.gosterilenler.append(hatirlatici.id)
                gorev = yonetici.id_ile_bul(hatirlatici.gorev_id)
                metin = metin + hatirlatici.ozet()
                if gorev is not None:
                    metin = metin + f" ({gorev.baslik})"
                metin = metin + "\n"
                sayi = sayi + 1
        if sayi > 0:
            messagebox.showinfo("Hatırlatıcı", f"Zamanı gelen {sayi} hatırlatıcın var:\n\n{metin}")
        self.kontrol_id = self.after(60000, self.hatirlatici_kontrol)

    def mod_degistir(self):
        if ctk.get_appearance_mode() == "Light":
            ctk.set_appearance_mode("dark")
            self.mod_dugmesi.configure(text="☀\nAçık")
        else:
            ctk.set_appearance_mode("light")
            self.mod_dugmesi.configure(text="☾\nKoyu")
        self.after(80, self.aktif_sayfa.yenile)

    def cikis_yap(self):
        if messagebox.askyesno("Çıkış", "Hesabından çıkmak istiyor musun?"):
            if self.kontrol_id is not None:
                self.after_cancel(self.kontrol_id)
            self.cikis_yapildi = True
            self.destroy()
