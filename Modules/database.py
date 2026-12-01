# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 21:22:11 2026

@author: tinie
"""

import sqlite3
import config


def verbind_met_database():
    """Maakt verbinding met de SQLite-database."""
    verbinding = sqlite3.connect(config.DATABASE_PAD)
    verbinding.execute("PRAGMA foreign_keys = ON")
    verbinding.row_factory = sqlite3.Row
    return verbinding


def maak_tabellen():
    """Maakt de drie tabellen aan indien ze nog niet bestaan."""

    verbinding = verbind_met_database()
    cursor = verbinding.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Materiaal (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            naam TEXT NOT NULL,
            beschrijving TEXT,
            aantal INTEGER NOT NULL CHECK (aantal >= 0)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Lener (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            voornaam TEXT NOT NULL,
            familienaam TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Uitlening (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            materiaal_id INTEGER NOT NULL,
            lener_id INTEGER NOT NULL,
            uitleendatum TEXT NOT NULL,
            retourdatum TEXT,
            status TEXT NOT NULL DEFAULT 'uitgeleend',

            FOREIGN KEY (materiaal_id)
                REFERENCES Materiaal(id),

            FOREIGN KEY (lener_id)
                REFERENCES Lener(id),

            CHECK (status IN ('uitgeleend', 'teruggebracht'))
        )
    """)

    verbinding.commit()
    verbinding.close()


if __name__ == "__main__":
    maak_tabellen()
    print("Database en tabellen zijn succesvol aangemaakt.")