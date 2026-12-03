# -*- coding: utf-8 -*-
"""

@author: Hennaert Sari

Module voor het beheren van het materiaal
"""

from Modules.database import verbind_met_database
from Modules.domein import Materiaal

def materiaal_toevoegen():
    """Voegt nieuw materiaal toe aan de database."""
    naam = input("Naam materiaal: ")
    beschrijving = input("Beschrijving: ")
    aantal = int(input("Aantal: "))
    
    materiaal = Materiaal(naam, beschrijving, aantal)
    
    verbinding = verbind_met_database()
    cursor = verbinding.cursor()

    cursor.execute("""
        INSERT INTO Materiaal (naam, beschrijving, aantal)
        VALUES (?, ?, ?)
    """, (materiaal.naam, materiaal.beschrijving, materiaal.aantal))

    verbinding.commit()
    verbinding.close()

    print("Materiaal succesvol toegevoegd!")


def materiaal_tonen():
    """Toont alle beschikbare materialen."""
    verbinding = verbind_met_database()
    cursor = verbinding.cursor()

    cursor.execute("SELECT * FROM Materiaal")
    materialen = cursor.fetchall()

    verbinding.close()

    if not materialen:
        print("Er zijn nog geen materialen geregistreerd.")
        return

    for materiaal in materialen:
        print(
            f"ID: {materiaal['id']} | "
            f"Naam: {materiaal['naam']} | "
            f"Beschrijving: {materiaal['beschrijving']} | "
            f"Aantal: {materiaal['aantal']}"
        )


def materiaal_aanpassen():
    """Past bestaand materiaal aan."""
    materiaal_tonen()

    materiaal_id = int(input("Geef het ID van het materiaal: "))
    naam = input("Nieuwe naam: ")
    beschrijving = input("Nieuwe beschrijving: ")
    aantal = int(input("Nieuw aantal: "))

    verbinding = verbind_met_database()
    cursor = verbinding.cursor()

    cursor.execute("""
        UPDATE Materiaal
        SET naam = ?, beschrijving = ?, aantal = ?
        WHERE id = ?
    """, (naam, beschrijving, aantal, materiaal_id))

    verbinding.commit()

    if cursor.rowcount == 0:
        print("Materiaal niet gevonden.")
    else:
        print("Materiaal succesvol aangepast.")

    verbinding.close()


def materiaal_verwijderen():
    """Verwijdert materiaal uit de database."""
    materiaal_tonen()

    materiaal_id = int(input("Geef het ID van het materiaal: "))

    verbinding = verbind_met_database()
    cursor = verbinding.cursor()

    try:
        cursor.execute(
            "DELETE FROM Materiaal WHERE id = ?",
            (materiaal_id,)
        )
        verbinding.commit()

        if cursor.rowcount == 0:
            print("Materiaal niet gevonden.")
        else:
            print("Materiaal succesvol verwijderd.")

    except Exception as fout:
        verbinding.rollback()
        print(f"Materiaal kan niet verwijderd worden: {fout}")

    finally:
        verbinding.close()