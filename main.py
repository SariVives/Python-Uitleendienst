# -*- coding: utf-8 -*-
"""
@author: Hennaert Sari

Programma Uitleendienst

"""
from Modules.database import maak_tabellen

from Modules.materiaal import (
    materiaal_toevoegen,
    materiaal_tonen,
    materiaal_aanpassen,
    materiaal_verwijderen
)

from Modules.lener import (
    lener_toevoegen,
    leners_tonen,
    lener_aanpassen,
    lener_verwijderen
)

from Modules.uitlening import (
    materiaal_uitlenen,
    uitleningen_tonen,
    actieve_uitleningen_tonen,
    materiaal_terugbrengen
)

from Modules.rapport import (
    exporteer_uitleningen,
    exporteer_beschikbaar_materiaal
)

def toon_menu():
    """Toont het hoofdmenu."""

    print("\n========== UITLEENDIENST ==========")
    print("1. Materiaal toevoegen")
    print("2. Materiaal tonen")
    print("3. Materiaal aanpassen")
    print("4. Materiaal verwijderen")
    print("-----------------------------------")
    print("5. Lener toevoegen")
    print("6. Leners tonen")
    print("7. Lener aanpassen")
    print("8. Lener verwijderen")
    print("-----------------------------------")
    print("9. Materiaal uitlenen")
    print("10. Alle uitleningen tonen")
    print("11. Actieve uitleningen tonen")
    print("12. Materiaal terugbrengen")
    print("13. Uitleningen exporteren naar CSV")
    print("14. Beschikbaar materiaal exporteren naar CSV")
    print("-----------------------------------")
    print("0. Afsluiten")
    print("===================================")


def main():
    """Start het hoofdprogramma."""

    maak_tabellen()

    while True:
        toon_menu()

        keuze = input("Maak je keuze: ")

        if keuze == "1":
            materiaal_toevoegen()

        elif keuze == "2":
            materiaal_tonen()

        elif keuze == "3":
            materiaal_aanpassen()

        elif keuze == "4":
            materiaal_verwijderen()

        elif keuze == "5":
            lener_toevoegen()

        elif keuze == "6":
            leners_tonen()

        elif keuze == "7":
            lener_aanpassen()

        elif keuze == "8":
            lener_verwijderen()

        elif keuze == "9":
            materiaal_uitlenen()

        elif keuze == "10":
            uitleningen_tonen()

        elif keuze == "11":
            actieve_uitleningen_tonen()

        elif keuze == "12":
            materiaal_terugbrengen()
            
        elif keuze == "13":
            exporteer_uitleningen()
            
        elif keuze == "14":
            exporteer_beschikbaar_materiaal()
            
        elif keuze == "0":
            print("De uitleendienst wordt afgesloten.")
            break

        else:
            print("Ongeldige keuze. Probeer opnieuw.")


if __name__ == "__main__":
    main()