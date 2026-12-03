# -*- coding: utf-8 -*-
"""

@author: Hennaert Sari

Module voor het beheren van de leners.
"""
from Modules.database import verbind_met_database


def lener_toevoegen():
    """Registreert een nieuwe lener."""

    voornaam = input("Voornaam: ")
    familienaam = input("Familienaam: ")
    email = input("E-mailadres: ")

    verbinding = verbind_met_database()
    cursor = verbinding.cursor()

    try:
        cursor.execute("""
            INSERT INTO Lener (voornaam, familienaam, email)
            VALUES (?, ?, ?)
        """, (voornaam, familienaam, email))

        verbinding.commit()
        print("Lener succesvol toegevoegd.")

    except Exception as fout:
        verbinding.rollback()
        print(f"Fout bij toevoegen: {fout}")

    finally:
        verbinding.close()


def leners_tonen():
    """Toont alle geregistreerde leners."""

    verbinding = verbind_met_database()
    cursor = verbinding.cursor()

    cursor.execute("SELECT * FROM Lener")
    leners = cursor.fetchall()

    verbinding.close()

    if not leners:
        print("Er zijn nog geen leners geregistreerd.")
        return

    for lener in leners:
        print(
            f"ID: {lener['id']} | "
            f"Naam: {lener['voornaam']} "
            f"{lener['familienaam']} | "
            f"E-mail: {lener['email']}"
        )


def lener_aanpassen():
    """Past de gegevens van een lener aan."""

    leners_tonen()

    lener_id = int(input("Geef het ID van de lener: "))
    voornaam = input("Nieuwe voornaam: ")
    familienaam = input("Nieuwe familienaam: ")
    email = input("Nieuw e-mailadres: ")

    verbinding = verbind_met_database()
    cursor = verbinding.cursor()

    try:
        cursor.execute("""
            UPDATE Lener
            SET voornaam = ?, familienaam = ?, email = ?
            WHERE id = ?
        """, (voornaam, familienaam, email, lener_id))

        verbinding.commit()

        if cursor.rowcount == 0:
            print("Lener niet gevonden.")
        else:
            print("Lener succesvol aangepast.")

    except Exception as fout:
        verbinding.rollback()
        print(f"Fout bij aanpassen: {fout}")

    finally:
        verbinding.close()


def lener_verwijderen():
    """Verwijdert een lener."""

    leners_tonen()

    lener_id = int(input("Geef het ID van de lener: "))

    verbinding = verbind_met_database()
    cursor = verbinding.cursor()

    try:
        cursor.execute(
            "DELETE FROM Lener WHERE id = ?",
            (lener_id,)
        )

        verbinding.commit()

        if cursor.rowcount == 0:
            print("Lener niet gevonden.")
        else:
            print("Lener succesvol verwijderd.")

    except Exception as fout:
        verbinding.rollback()
        print(
            "Lener kan niet verwijderd worden. "
            f"Mogelijk bestaan er nog uitleningen: {fout}"
        )

    finally:
        verbinding.close()
