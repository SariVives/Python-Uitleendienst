# -*- coding: utf-8 -*-
"""

@author: Hennaert Sari

Module voor het exporteren naar CSV.
"""
import csv
from Modules.database import verbind_met_database


def exporteer_uitleningen():
    """Exporteert alle uitleningen naar een CSV-bestand."""

    verbinding = verbind_met_database()
    cursor = verbinding.cursor()

    try:
        cursor.execute("""
            SELECT
                Uitlening.id,
                Materiaal.naam AS materiaal,
                Lener.voornaam,
                Lener.familienaam,
                Lener.email,
                Uitlening.uitleendatum,
                Uitlening.retourdatum,
                Uitlening.status
            FROM Uitlening
            JOIN Materiaal
                ON Uitlening.materiaal_id = Materiaal.id
            JOIN Lener
                ON Uitlening.lener_id = Lener.id
            ORDER BY Uitlening.id
        """)

        uitleningen = cursor.fetchall()

        with open("uitleningen.csv", "w", newline="",
                  encoding="utf-8-sig") as bestand:

            schrijver = csv.writer(bestand, delimiter=";")

            schrijver.writerow([
                "ID",
                "Materiaal",
                "Voornaam",
                "Familienaam",
                "E-mail",
                "Uitleendatum",
                "Retourdatum",
                "Status"
            ])

            for uitlening in uitleningen:
                schrijver.writerow([
                    uitlening["id"],
                    uitlening["materiaal"],
                    uitlening["voornaam"],
                    uitlening["familienaam"],
                    uitlening["email"],
                    uitlening["uitleendatum"],
                    uitlening["retourdatum"],
                    uitlening["status"]
                ])

        print("Uitleningen succesvol geëxporteerd naar uitleningen.csv.")

    except Exception as fout:
        print(f"Fout bij exporteren: {fout}")

    finally:
        verbinding.close()


def exporteer_beschikbaar_materiaal():
    """Exporteert het materiaal en de actuele voorraad naar CSV."""

    verbinding = verbind_met_database()
    cursor = verbinding.cursor()

    try:
        cursor.execute("""
            SELECT
                Materiaal.id,
                Materiaal.naam,
                Materiaal.beschrijving,
                Materiaal.aantal AS totaal,
                COUNT(Uitlening.id) AS uitgeleend,
                Materiaal.aantal - COUNT(Uitlening.id) AS beschikbaar
            FROM Materiaal
            LEFT JOIN Uitlening
                ON Materiaal.id = Uitlening.materiaal_id
                AND Uitlening.status = 'uitgeleend'
            GROUP BY
                Materiaal.id,
                Materiaal.naam,
                Materiaal.beschrijving,
                Materiaal.aantal
            ORDER BY Materiaal.naam
        """)

        materialen = cursor.fetchall()

        with open("beschikbaar_materiaal.csv", "w", newline="",
                  encoding="utf-8-sig") as bestand:

            schrijver = csv.writer(bestand, delimiter=";")

            schrijver.writerow([
                "ID",
                "Materiaal",
                "Beschrijving",
                "Totaal",
                "Uitgeleend",
                "Beschikbaar"
            ])

            for materiaal in materialen:
                schrijver.writerow([
                    materiaal["id"],
                    materiaal["naam"],
                    materiaal["beschrijving"],
                    materiaal["totaal"],
                    materiaal["uitgeleend"],
                    materiaal["beschikbaar"]
                ])

        print(
            "Materiaal succesvol geëxporteerd "
            "naar beschikbaar_materiaal.csv."
        )

    except Exception as fout:
        print(f"Fout bij exporteren: {fout}")

    finally:
        verbinding.close()
