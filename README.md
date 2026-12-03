# **Uitleendienst**



## 1\. Doel van de applicatie



De applicatie Uitleendienst is een Python-programma waarmee materiaal beheerd en uitgeleend kan worden aan geregistreerde leners.



De applicatie maakt gebruik van een SQLite-database om de gegevens op een gestructureerde manier te bewaren.



## 2\. Gerealiseerde functionaliteiten



### Materiaalbeheer



* Materiaal toevoegen.



* Alle materialen tonen.



* Bestaand materiaal aanpassen.



* Materiaal verwijderen.



### Lenerbeheer



* Nieuwe leners registreren.
* Alle leners tonen.
* Lenergegevens aanpassen.
* Leners verwijderen.



### Uitleningen



* Materiaal uitlenen aan een geregistreerde lener.



* Alle uitleningen raadplegen.



* Actieve uitleningen tonen.



* Materiaal als teruggebracht registreren.



* Controleren of er nog voldoende voorraad beschikbaar is.



### Rapportering



* Alle uitleningen exporteren naar CSV.



* Beschikbare materiaalvoorraad exporteren naar CSV.



* De CSV-bestanden kunnen geopend worden in Excel.



### Objectgericht programmeren



De applicatie maakt gebruik van een domeinklasse Materiaal om materiaalobjecten aan te maken. Elk materiaalobject bevat een naam, beschrijving en aantal.



## 3\. Technologieën



De applicatie is ontwikkeld met Python en maakt gebruik van:



* Python



* SQLite3 voor databasebeheer



* CSV voor het exporteren van rapporten



* Git en GitHub voor versiebeheer



Er zijn geen externe Python-pakketten nodig.
De applicatie gebruikt uitsluitend standaardbibliotheken van Python. Er zijn dus geen externe packages vereist.



## 4\. Projectstructuur



Uitleendienst/

│

├── Modules/

│   ├── \_\_init\_\_.py

│   ├── database.py

│   ├── domein.py

│   ├── materiaal.py

│   ├── lener.py

│   ├── uitlening.py

│   └── rapport.py

│

├── main.py

├── config.py

├── config\_example.py

├── uitleendienst.db

├── README.md

└── .gitignore



Opmerking: config.py en uitleendienst.db worden lokaal aangemaakt en zijn niet opgenomen in de Git-repository.



## 5\. Installatie en ingebruikname



### Stap 1: Repository ophalen



Clone de Git-repository naar de gewenste locatie.



### Stap 2: Virtuele omgeving aanmaken



Maak in de projectmap een virtuele omgeving aan:



python -m venv .venv



Activeer de virtuele omgeving:



Windows:



.venv\\Scripts\\activate



### Stap 3: Instellingenbestand aanmaken



Kopieer config\_example.py naar config.py.



copy config\_example.py config.py



Pas indien nodig de waarde van DATABASE\_PAD aan in config.py.



Het instellingenbestand bevat het pad naar de SQLite-database. De database wordt standaard aangemaakt in de hoofdmap van het project.



### Stap 4: Applicatie starten



Start de applicatie vanuit de hoofdmap van het project:



python main.py



Bij het opstarten worden de benodigde databasetabellen automatisch aangemaakt indien ze nog niet bestaan.



## 6\. Database



De applicatie gebruikt een SQLite-database met drie tabellen:



* Materiaal: bevat de gegevens van het uitleenbare materiaal.



* Lener: bevat de gegevens van de geregistreerde leners.



* Uitlening: registreert welke materialen aan welke leners uitgeleend zijn.



De database wordt standaard opgeslagen als uitleendienst.db in de hoofdmap van het project.



De databasebestanden worden niet opgenomen in de Git-repository. Bij een nieuwe installatie wordt een lege database aangemaakt. Bestaande gegevens moeten afzonderlijk overgezet worden indien nodig.



## 7\. Configuratie en gevoelige gegevens



De database-instellingen worden bijgehouden in config.py.



Dit bestand wordt bewust niet opgenomen in de Git-repository. In de repository staat wel config\_example.py, zodat duidelijk is hoe het instellingenbestand opgebouwd moet worden.

## 

## 8\. CSV-rapporten



De applicatie kan twee rapporten genereren:



* uitleningen.csv: overzicht van alle geregistreerde uitleningen.



* beschikbaar\_materiaal.csv: overzicht van het materiaal en de actuele beschikbare voorraad.



Deze bestanden worden aangemaakt in de huidige werkmap en worden niet opgenomen in de Git-repository.

