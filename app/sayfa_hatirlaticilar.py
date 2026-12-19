from datetime import datetime
from tkinter import messagebox
import customtkinter as ctk
from hatirlatici import Hatirlatici
import tema


class HatirlaticiKarti(ctk.CTkFrame):
    def __init__(self, master, sayfa, hatirlatici, gorev_adi, secili):
        super().__init__(master, fg_color=tema.kart_rengi, corner_radius=12, border_width=2,
                         border_color=tema.kart_rengi)
        self.sayfa = sayfa
        self.hatirlatici = hatirlatici
        self.secili_yap(secili)

        if hatirlatici.aktif == 1:
            renk = tema.sari
            isaret_rengi = tema.koyu_sari
            baslik_rengi = tema.yazi_rengi
        else:
            renk = tema.ikinci_renk
            isaret_rengi = tema.soluk_yazi
            baslik_rengi = tema.soluk_yazi
        ikon = tema.Daire(self, "◉", renk, isaret_rengi)
        ikon.tiklaninca(self.tiklandi)
        ikon.grid(row=0, column=0, rowspan=2, padx=(12, 10), pady=10)

        baslik = ctk.CTkLabel(self, text=gorev_adi, height=22, anchor="w", text_color=baslik_rengi,
                              font=ctk.CTkFont(size=14, weight="bold"))
        baslik.grid(row=0, column=1, sticky="sw", pady=(10, 0))

        bilgi_yazisi = f"{hatirlatici.tarih} · {hatirlatici.saat}"
        if hatirlatici.mesaj is not None and hatirlatici.mesaj != "":
            bilgi_yazisi = bilgi_yazisi + f" · {hatirlatici.mesaj}"
        bilgi = ctk.CTkLabel(self, text=bilgi_yazisi, height=20, anchor="w", text_color=tema.soluk_yazi,
                             font=ctk.CTkFont(size=12))
        bilgi.grid(row=1, column=1, sticky="nw", pady=(0, 10))
        self.grid_columnconfigure(1, weight=1)

        if hatirlatici.aktif == 1:
            kapat = tema.ikinci_dugme(self, "Kapat", self.kapat, 70)
            kapat.configure(height=30)
            kapat.grid(row=0, column=2, rowspan=2, padx=12)
        else:
            durum = ctk.CTkLabel(self, text="Kapalı", text_color=tema.soluk_yazi)
            durum.grid(row=0, column=2, rowspan=2, padx=16)

        for parca in [self, baslik, bilgi]:
            parca.bind("<Button-1>", self.tiklandi)

    def secili_yap(self, secili):
        if secili:
            self.configure(border_color=tema.ana_renk)
        else:
            self.configure(border_color=tema.kart_rengi)

    def tiklandi(self, event=None):
        self.sayfa.hatirlatici_sec(self.hatirlatici.id)

    def kapat(self):
        self.sayfa.hatirlatici_kapat(self.hatirlatici.id)


class HatirlaticiSayfasi(ctk.CTkFrame):
    def __init__(self, master, ana):
        super().__init__(master, fg_color="transparent")
        self.ana = ana
        self.secili_id = None
        self.kartlar = []
        self.hatirlaticilar = []
        self.gorev_idleri = {}
        self.yonetici = None

        ust = ctk.CTkFrame(self, fg_color="transparent")
        ust.pack(fill="x")
        tema.sayfa_basligi(ust, "Hatırlatıcılar").pack(fill="x")
        self.ozet_etiket = tema.etiket(ust, "")
        self.ozet_etiket.pack(fill="x")

        govde = ctk.CTkFrame(self, fg_color="transparent")
        govde.pack(fill="both", expand=True, pady=(12, 0))
        self.liste = ctk.CTkScrollableFrame(govde, fg_color="transparent")
        self.liste.pack(side="left", fill="both", expand=True)

        form = ctk.CTkFrame(govde, width=300, fg_color=tema.kart_rengi, corner_radius=14)
        form.pack(side="left", fill="y", padx=(12, 0))
        form.pack_propagate(False)

        self.form_baslik = ctk.CTkLabel(form, text="Yeni hatırlatıcı", anchor="w", text_color=tema.yazi_rengi,
                                        font=ctk.CTkFont(size=16, weight="bold"))
        self.form_baslik.pack(fill="x", padx=16, pady=(14, 8))

        tema.etiket(form, "Görev").pack(fill="x", padx=16)
        self.gorev_secim = tema.secim_kutusu(form, ["Görev yok"])
        self.gorev_secim.pack(fill="x", padx=16, pady=(0, 8))

        tema.etiket(form, "Tarih").pack(fill="x", padx=16)
        tarih_satiri = ctk.CTkFrame(form, fg_color="transparent")
        tarih_satiri.pack(fill="x", padx=16, pady=(0, 8))
        self.tarih_giris = tema.giris_kutusu(tarih_satiri, "GG.AA.YYYY")
        self.tarih_giris.pack(side="left", fill="x", expand=True)
        bugun = tema.ikinci_dugme(tarih_satiri, "Bugün", self.bugun_yaz, 64)
        bugun.configure(height=36)
        bugun.pack(side="left", padx=(6, 0))

        tema.etiket(form, "Saat").pack(fill="x", padx=16)
        self.saat_giris = tema.giris_kutusu(form, "SS:DD")
        self.saat_giris.pack(fill="x", padx=16, pady=(0, 8))

        tema.etiket(form, "Mesaj").pack(fill="x", padx=16)
        self.mesaj_giris = tema.giris_kutusu(form, "Örn. Zip dosyasını yükle")
        self.mesaj_giris.pack(fill="x", padx=16, pady=(0, 16))

        tema.ana_dugme(form, "Kaydet", self.kaydet).pack(fill="x", padx=16, pady=(0, 6))
        alt = ctk.CTkFrame(form, fg_color="transparent")
        alt.pack(fill="x", padx=16)
        tema.ikinci_dugme(alt, "Sil", self.sil, 100).pack(side="left", fill="x", expand=True, padx=(0, 3))
        tema.ikinci_dugme(alt, "Temizle", self.formu_temizle, 100).pack(side="left", fill="x",
                                                                        expand=True, padx=(3, 0))

    def siralama_anahtari(self, hatirlatici):
        return datetime.strptime(hatirlatici.tarih + " " + hatirlatici.saat, "%d.%m.%Y %H:%M")

    def yenile(self):
        self.yonetici = self.ana.gorev_yoneticisi()
        self.hatirlaticilar = self.ana.hatirlatici_listesi()
        self.hatirlaticilar.sort(key=self.siralama_anahtari)

        self.gorev_idleri = {}
        secenekler = []
        for gorev in self.yonetici.gorevler:
            baslik = gorev.baslik
            if len(baslik) > 24:
                baslik = baslik[:24] + "..."
            metin = f"#{gorev.id} {baslik}"
            self.gorev_idleri[metin] = gorev.id
            secenekler.append(metin)
        if len(secenekler) == 0:
            secenekler.append("Görev yok")
        self.gorev_secim.configure(values=secenekler)
        if self.gorev_secim.get() not in secenekler:
            self.gorev_secim.set(secenekler[0])

        aktif = 0
        bugun = 0
        for hatirlatici in self.hatirlaticilar:
            if hatirlatici.aktif == 1:
                aktif = aktif + 1
                if tema.gun_farki(hatirlatici.tarih) == 0:
                    bugun = bugun + 1
        self.ozet_etiket.configure(text=f"{aktif} açık hatırlatıcı · {bugun} tanesi bugün")
        self.listeyi_goster()

    def gorev_adi(self, gorev_id):
        gorev = self.yonetici.id_ile_bul(gorev_id)
        if gorev is None:
            return "Silinmiş görev"
        return gorev.baslik

    def listeyi_goster(self):
        for parca in self.liste.winfo_children():
            parca.destroy()
        self.kartlar = []

        gruplar = {"Bugün": [], "Yaklaşan": [], "Geçmiş": [], "Kapalı": []}
        for hatirlatici in self.hatirlaticilar:
            if hatirlatici.aktif == 0:
                gruplar["Kapalı"].append(hatirlatici)
            else:
                fark = tema.gun_farki(hatirlatici.tarih)
                if fark == 0:
                    gruplar["Bugün"].append(hatirlatici)
                elif fark > 0:
                    gruplar["Yaklaşan"].append(hatirlatici)
                else:
                    gruplar["Geçmiş"].append(hatirlatici)

        for grup in gruplar:
            if len(gruplar[grup]) == 0:
                continue
            baslik = tema.etiket(self.liste, f"{grup} ({len(gruplar[grup])})")
            baslik.pack(fill="x", pady=(6, 4))
            for hatirlatici in gruplar[grup]:
                kart = HatirlaticiKarti(self.liste, self, hatirlatici, self.gorev_adi(hatirlatici.gorev_id),
                                        hatirlatici.id == self.secili_id)
                kart.pack(fill="x", pady=(0, 8), padx=(0, 6))
                self.kartlar.append(kart)

        if len(self.hatirlaticilar) == 0:
            bos = tema.etiket(self.liste, "Henüz hatırlatıcı eklemedin")
            bos.configure(anchor="center")
            bos.pack(fill="x", pady=40)

    def hatirlatici_bul(self, hatirlatici_id):
        for hatirlatici in self.hatirlaticilar:
            if hatirlatici.id == hatirlatici_id:
                return hatirlatici
        return None

    def hatirlatici_sec(self, hatirlatici_id):
        hatirlatici = self.hatirlatici_bul(hatirlatici_id)
        if hatirlatici is None:
            return
        self.secili_id = hatirlatici_id
        for kart in self.kartlar:
            kart.secili_yap(kart.hatirlatici.id == hatirlatici_id)

        self.form_baslik.configure(text="Hatırlatıcıyı düzenle")
        for metin in self.gorev_idleri:
            if self.gorev_idleri[metin] == hatirlatici.gorev_id:
                self.gorev_secim.set(metin)
        self.tarih_giris.delete(0, "end")
        self.tarih_giris.insert(0, hatirlatici.tarih)
        self.saat_giris.delete(0, "end")
        self.saat_giris.insert(0, hatirlatici.saat)
        self.mesaj_giris.delete(0, "end")
        if hatirlatici.mesaj is not None:
            self.mesaj_giris.insert(0, hatirlatici.mesaj)

    def formu_temizle(self):
        self.secili_id = None
        for kart in self.kartlar:
            kart.secili_yap(False)
        self.form_baslik.configure(text="Yeni hatırlatıcı")
        self.tarih_giris.delete(0, "end")
        self.saat_giris.delete(0, "end")
        self.mesaj_giris.delete(0, "end")

    def bugun_yaz(self):
        self.tarih_giris.delete(0, "end")
        self.tarih_giris.insert(0, tema.bugunun_tarihi())

    def kaydet(self):
        metin = self.gorev_secim.get()
        if metin not in self.gorev_idleri:
            messagebox.showwarning("Uyarı", "Önce Görevler sayfasından bir görev ekle")
            return
        gorev_id = self.gorev_idleri[metin]

        try:
            hatirlatici = Hatirlatici(self.secili_id, gorev_id, self.tarih_giris.get().strip(),
                                      self.saat_giris.get().strip(), self.mesaj_giris.get().strip(), 1)
            if self.secili_id is None:
                self.ana.db.hatirlatici_ekle(hatirlatici.gorev_id, hatirlatici.tarih, hatirlatici.saat,
                                             hatirlatici.mesaj)
                mesaj = "Hatırlatıcı eklendi"
            else:
                self.ana.db.hatirlatici_guncelle(self.secili_id, hatirlatici.gorev_id, hatirlatici.tarih,
                                                 hatirlatici.saat, hatirlatici.mesaj)
                mesaj = "Hatırlatıcı güncellendi"
        except Exception as hata:
            messagebox.showerror("Hata", str(hata))
            return

        messagebox.showinfo("Bilgi", mesaj)
        self.formu_temizle()
        self.yenile()

    def sil(self):
        if self.secili_id is None:
            messagebox.showwarning("Uyarı", "Önce listeden bir hatırlatıcı seç")
            return
        if not messagebox.askyesno("Hatırlatıcıyı sil", "Seçili hatırlatıcı silinsin mi?"):
            return
        try:
            self.ana.db.hatirlatici_sil(self.secili_id)
        except Exception as hata:
            messagebox.showerror("Hata", str(hata))
            return
        self.formu_temizle()
        self.yenile()

    def hatirlatici_kapat(self, hatirlatici_id):
        hatirlatici = self.hatirlatici_bul(hatirlatici_id)
        if hatirlatici is None:
            return
        try:
            hatirlatici.kapat()
            self.ana.db.hatirlatici_kapat(hatirlatici.id)
        except Exception as hata:
            messagebox.showerror("Hata", str(hata))
            return
        self.yenile()
