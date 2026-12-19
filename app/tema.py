from datetime import datetime
import customtkinter as ctk

arka_plan = ("#E4EAEE", "#121D26")
menu_rengi = ("#D3DDE3", "#0D161D")
kart_rengi = ("#F3F6F8", "#1A2833")
kutu_rengi = ("#FFFFFF", "#22323E")
yazi_rengi = ("#14283A", "#E3ECF2")
soluk_yazi = ("#5B6E7C", "#8FA3B2")
ana_renk = ("#1B3346", "#3F75A0")
ana_renk_uzerinde = ("#28455C", "#4C86B3")
ikinci_renk = ("#C4CFD6", "#2A3B48")
ikinci_renk_uzerinde = ("#B2C0C9", "#344857")
secili_renk = ("#FFFFFF", "#3F75A0")

kirmizi = "#D64545"
turuncu = "#E8912D"
yesil = "#2FA572"
gri = "#8A9AA6"
sari = "#F6C453"
koyu_sari = "#5A3D00"

kubbe_acik = ["#2C5170", "#7F9DB2", "#E4EAEE"]
kubbe_koyu = ["#07131D", "#1F3A52", "#121D26"]

oncelik_renkleri = {"Yüksek": kirmizi, "Orta": turuncu, "Düşük": gri}
kategori_renkleri = ["#3B8ED0", "#E8912D", "#2FA572", "#8E6BD8", "#D64545"]

gun_adlari = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]
kisa_gun_adlari = ["Pzt", "Sal", "Çar", "Per", "Cum", "Cmt", "Paz"]
ay_adlari = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz",
             "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]


def renk_sec(renk):
    if ctk.get_appearance_mode() == "Dark":
        return renk[1]
    return renk[0]


def renk_karistir(renk1, renk2, oran):
    if oran > 1:
        oran = 1
    if oran < 0:
        oran = 0
    k1 = int(renk1[1:3], 16)
    y1 = int(renk1[3:5], 16)
    m1 = int(renk1[5:7], 16)
    k2 = int(renk2[1:3], 16)
    y2 = int(renk2[3:5], 16)
    m2 = int(renk2[5:7], 16)
    k = int(k1 + (k2 - k1) * oran)
    y = int(y1 + (y2 - y1) * oran)
    m = int(m1 + (m2 - m1) * oran)
    return f"#{k:02x}{y:02x}{m:02x}"


def kubbe_rengi(oran):
    if ctk.get_appearance_mode() == "Dark":
        renkler = kubbe_koyu
    else:
        renkler = kubbe_acik
    if oran < 0.55:
        return renk_karistir(renkler[0], renkler[1], oran / 0.55)
    return renk_karistir(renkler[1], renkler[2], (oran - 0.55) / 0.45)


def kalan_yazisi(gun):
    if gun < 0:
        return f"{-gun} gün gecikti"
    elif gun == 0:
        return "Bugün"
    elif gun == 1:
        return "Yarın"
    else:
        return f"{gun} gün kaldı"


def uzun_tarih(tarih):
    return f"{tarih.day} {ay_adlari[tarih.month - 1]} {tarih.year}, {gun_adlari[tarih.weekday()]}"


def kisa_tarih(metin):
    tarih = datetime.strptime(metin, "%d.%m.%Y")
    return f"{tarih.day} {ay_adlari[tarih.month - 1]} {gun_adlari[tarih.weekday()]}"


def bugunun_tarihi():
    return datetime.now().strftime("%d.%m.%Y")


def gun_farki(metin):
    tarih = datetime.strptime(metin, "%d.%m.%Y")
    bugun = datetime.strptime(bugunun_tarihi(), "%d.%m.%Y")
    return (tarih - bugun).days


def etiket(master, yazi):
    return ctk.CTkLabel(master, text=yazi, height=20, text_color=soluk_yazi, anchor="w",
                        font=ctk.CTkFont(size=12))


def sayfa_basligi(master, yazi):
    return ctk.CTkLabel(master, text=yazi, text_color=yazi_rengi, anchor="w",
                        font=ctk.CTkFont(size=24, weight="bold"))


def giris_kutusu(master, ipucu=""):
    return ctk.CTkEntry(master, placeholder_text=ipucu, height=36, corner_radius=8,
                        border_width=0, fg_color=kutu_rengi, text_color=yazi_rengi)


def ana_dugme(master, yazi, komut, genislik=140):
    return ctk.CTkButton(master, text=yazi, command=komut, width=genislik, height=38,
                         corner_radius=10, fg_color=ana_renk, hover_color=ana_renk_uzerinde,
                         text_color="white", font=ctk.CTkFont(size=13, weight="bold"))


def ikinci_dugme(master, yazi, komut, genislik=140):
    return ctk.CTkButton(master, text=yazi, command=komut, width=genislik, height=38,
                         corner_radius=10, fg_color=ikinci_renk, hover_color=ikinci_renk_uzerinde,
                         text_color=yazi_rengi, font=ctk.CTkFont(size=13, weight="bold"))


def secim_kutusu(master, secenekler):
    return ctk.CTkOptionMenu(master, values=secenekler, height=36, corner_radius=8,
                             fg_color=kutu_rengi, button_color=ikinci_renk,
                             button_hover_color=ikinci_renk_uzerinde, text_color=yazi_rengi,
                             dropdown_fg_color=kutu_rengi, dropdown_text_color=yazi_rengi,
                             dropdown_hover_color=ikinci_renk)


def parcali_secim(master, secenekler, komut=None):
    return ctk.CTkSegmentedButton(master, values=secenekler, command=komut, height=34,
                                  fg_color=ikinci_renk, selected_color=secili_renk,
                                  selected_hover_color=secili_renk, unselected_color=ikinci_renk,
                                  unselected_hover_color=ikinci_renk_uzerinde, text_color=yazi_rengi)


class Daire(ctk.CTkFrame):
    def __init__(self, master, isaret, renk, isaret_rengi, boyut=34):
        super().__init__(master, width=boyut, height=boyut, corner_radius=boyut // 2, fg_color=renk)
        self.yazi = ctk.CTkLabel(self, text=isaret, width=boyut - 10, height=boyut - 10,
                                 fg_color="transparent", text_color=isaret_rengi,
                                 font=ctk.CTkFont(size=boyut // 2 - 2, weight="bold"))
        self.yazi.place(relx=0.5, rely=0.5, anchor="center")

    def tiklaninca(self, komut):
        self.bind("<Button-1>", komut)
        self.yazi.bind("<Button-1>", komut)
