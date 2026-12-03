# -*- coding: utf-8 -*-
"""
@author: Hennaert Sari

Module voor het beheren van de uitleningen

"""

from Modules.database import verbind_met_database
from datetime import date


def materiaal_uitlenen():
    """Registreert een nieuwe uitlening."""

    verbinding = verbind_met_database()
    cursor = verbinding.cursor()

    # Materiaal kiezen
    cursor.execute("SELECT * FROM Materiaal")
    materialen = cursor.fetchall()

    if not materialen:
        print("Er is geen materiaal beschikbaar.")
        verbinding.close()
        return

    print("\n--- Beschikbaar materiaal ---")

    for materiaal in materialen:
        print(
            f"ID: {materiaal['id']} | "
            f"{materiaal['naam']} | "
            f"Aantal: {materiaal['aantal']}"
        )

    materiaal_id = int(input("ID van het materiaal: "))

    # Controleren of het materiaal bestaat
    cursor.execute(
        "SELECT * FROM Materiaal WHERE id = ?",
        (materiaal_id,)
    )
    materiaal = cursor.fetchone()

    if materiaal is None:
        print("Materiaal niet gevonden.")
        verbinding.close()
        return

    # Controleren hoeveel stuks nog uitgeleend kunnen worden
    cursor.execute("""
        SELECT COUNT(*) AS aantal
        FROM Uitlening
        WHERE materiaal_id = ?
        AND status = 'uitgeleend'
    """, (materiaal_id,))

    uitgeleend = cursor.fetchone()["aantal"]

    if uitgeleend >= materiaal["aantal"]:
        print("Er is geen voorraad meer beschikbaar.")
        verbinding.close()
        return

    # Lener kiezen
    cursor.execute("SELECT * FROM Lener")
    leners = cursor.fetchall()

    if not leners:
        print("Er zijn nog geen leners geregistreerd.")
        verbinding.close()
        return

    print("\n--- Geregistreerde leners ---")

    for lener in leners:
        print(
            f"ID: {lener['id']} | "
            f"{lener['voornaam']} {lener['familienaam']}"
        )

    lener_id = int(input("ID van de lener: "))

    cursor.execute(
        "SELECT id FROM Lener WHERE id = ?",
        (lener_id,)
    )

    if cursor.fetchone() is None:
        print("Lener niet gevonden.")
        verbinding.close()
        return

    # Uitlening registreren
    cursor.execute("""
        INSERT INTO Uitlening
        (materiaal_id, lener_id, uitleendatum, status)
        VALUES (?, ?, ?, 'uitgeleend')
    """, (materiaal_id, lener_id, date.today().isoformat()))

    verbinding.commit()
    verbinding.close()

    print("Uitlening succesvol geregistreerd!")


def uitleningen_tonen():
    """Toont alle uitleningen."""

    verbinding = verbind_met_database()
    cursor = verbinding.cursor()

    cursor.execute("""
        SELECT
            Uitlening.id,
            Materiaal.naam,
            Lener.voornaam,
            Lener.familienaam,
            Uitlening.uitleendatum,
            Uitlening.retourdatum,
            Uitlening.status
        FROM Uitlening
        JOIN Materiaal ON Uitlening.materiaal_id = Materiaal.id
        JOIN Lener ON Uitlening.lener_id = Lener.id
        ORDER BY Uitlening.id
    """)

    uitleningen = cursor.fetchall()
    verbinding.close()

    if not uitleningen:
        print("Er zijn nog geen uitleningen geregistreerd.")
        return

    for uitlening in uitleningen:
        print(
            f"ID: {uitlening['id']} | "
            f"Materiaal: {uitlening['naam']} | "
            f"Lener: {uitlening['voornaam']} "
            f"{uitlening['familienaam']} | "
            f"Uitgeleend: {uitlening['uitleendatum']} | "
            f"Teruggebracht: {uitlening['retourdatum']} | "
            f"Status: {uitlening['status']}"
        )


def actieve_uitleningen_tonen():
    """Toont enkel de uitleningen die nog lopen."""

    verbinding = verbind_met_database()
    cursor = verbinding.cursor()

    cursor.execute("""
        SELECT
            Uitlening.id,
            Materiaal.naam,
            Lener.voornaam,
            Lener.familienaam,
            Uitlening.uitleendatum
        FROM Uitlening
        JOIN Materiaal ON Uitlening.materiaal_id = Materiaal.id
        JOIN Lener ON Uitlening.lener_id = Lener.id
        WHERE Uitlening.status = 'uitgeleend'
    """)

    uitleningen = cursor.fetchall()
    verbinding.close()

    if not uitleningen:
        print("Er zijn geen actieve uitleningen.")
        return

    for uitlening in uitleningen:
        print(
            f"ID: {uitlening['id']} | "
            f"Materiaal: {uitlening['naam']} | "
            f"Lener: {uitlening['voornaam']} "
            f"{uitlening['familienaam']} | "
            f"Datum: {uitlening['uitleendatum']}"
        )


def materiaal_terugbrengen():
    """Registreert dat materiaal werd teruggebracht."""

    actieve_uitleningen_tonen()

    uitlening_id = int(input("Geef het ID van de uitlening: "))

    verbinding = verbind_met_database()
    cursor = verbinding.cursor()

    cursor.execute("""
        UPDATE Uitlening
        SET status = 'teruggebracht',
            retourdatum = ?
        WHERE id = ?
        AND status = 'uitgeleend'
    """, (date.today().isoformat(), uitlening_id))

    verbinding.commit()

    if cursor.rowcount == 0:
        print("Geen actieve uitlening gevonden met dit ID.")
    else:
        print("Materiaal succesvol teruggebracht.")

    verbinding.close()