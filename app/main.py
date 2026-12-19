import os
import customtkinter as ctk
from veritabani import VeriTabani
from pencere_giris import GirisPenceresi
from pencere_ana import AnaPencere


def main():
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")
    klasor = os.path.dirname(os.path.abspath(__file__))
    db = VeriTabani(os.path.join(klasor, "..", "database", "yapilacaklar.db"))

    while True:
        giris = GirisPenceresi(db)
        giris.mainloop()
        if giris.kullanici is None:
            break

        ana = AnaPencere(db, giris.kullanici)
        ana.mainloop()
        if not ana.cikis_yapildi:
            break

    db.kapat()


main()
