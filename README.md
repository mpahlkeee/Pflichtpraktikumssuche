# Praktify

Lokale Flask-Anwendung für die Suche nach Pflichtpraktika für BWL-Studierende in Berlin.

Das Projekt wurde im Rahmen des Moduls Full Stack Web Development
an der Hochschule für Wirtschaft und Recht Berlin entwickelt.

## 1. Voraussetzungen

Für die lokale Ausführung der Anwendung werden folgende Programme benötigt:

- Python 3 (Entwicklungsumgebung: Python 3.14)
- pip (Python Package Manager)
- Git (alternativ Download als ZIP-Datei)
- Ein Webbrowser
- Optional: Visual Studio Code

## 2. Projekt herunterladen

Das Repository kann über folgenden Befehl lokal geklont werden:

```bash
git clone https://github.com/mpahlkeee/Pflichtpraktikumssuche.git
```

Anschließend in das Projektverzeichnis wechseln:

```bash
cd Pflichtpraktikumssuche
```

Alternativ kann das Projekt direkt über GitHub heruntergeladen werden:

1. [GitHub-Repository öffnen](https://github.com/mpahlkeee/Pflichtpraktikumssuche)
2. Auf den grünen Button `Code` klicken.
3. `Download ZIP` auswählen.
4. Die ZIP-Datei entpacken.
5. Den Projektordner in Visual Studio Code öffnen.
6. Ein Terminal im Projektordner öffnen.

## 3. Virtuelle Umgebung erstellen

Um die benötigten Python-Bibliotheken unabhängig von anderen
Projekten zu installieren, wird eine virtuelle Umgebung erstellt.

### macOS und Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows (PowerShell)

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Nach erfolgreicher Aktivierung erscheint `(.venv)` vor der
Eingabezeile im Terminal.

## 4. Abhängigkeiten installieren

Alle benötigten Python-Bibliotheken werden über die Datei
`requirements.txt` installiert.

```bash
python -m pip install -r requirements.txt
```

Die Anwendung verwendet unter anderem:

- Flask
- SQLAlchemy
- Flask-SQLAlchemy
- Flask-WTF
- WTForms
- Bootstrap-Flask
- Jinja2
- SQLite

## 5. Anwendung starten

Die Webanwendung kann über folgenden Befehl gestartet werden:

```bash
python -m flask --app app run
```

Nach erfolgreichem Start ist die Anwendung im Browser unter
folgender Adresse erreichbar:

[http://127.0.0.1:5000](http://127.0.0.1:5000)

Das Terminal muss während der Nutzung der Anwendung geöffnet bleiben.

### Alternativer Port

Sollte Port 5000 bereits belegt sein, kann die Anwendung über
einen alternativen Port gestartet werden:

```bash
python -m flask --app app run --port 5001
```

Die Anwendung ist anschließend unter folgender Adresse erreichbar:

[http://127.0.0.1:5001](http://127.0.0.1:5001)

## 6. Datenbank

Die Anwendung verwendet eine lokale SQLite-Datenbank (`database.db`).

Die Datenbank speichert unter anderem:

- Benutzerkonten
- Unternehmensprofile
- Praktikumsanzeigen
- Tätigkeitsbereiche
- Favoriten

Die Initialisierung der Datenbank erfolgt über die Anwendung.
Eine separate Installation eines Datenbankservers ist nicht notwendig.

Änderungen an den Daten werden lokal gespeichert.

## 7. Funktionen der Anwendung testen

Die Anwendung unterscheidet zwischen zwei Benutzerrollen:

- Studierende
- Unternehmen

Um die verschiedenen Funktionen der Anwendung zu testen,
empfehlen wir, jeweils ein Benutzerkonto pro Rolle anzulegen.

## 8. Rollen und Zugriffsberechtigungen testen

Die Anwendung verfügt über rollenbasierte Zugriffsberechtigungen.

Folgende Szenarien können getestet werden:

| Funktion | Studierende | Unternehmen |
| --- | --- | --- |
| Registrierung | Ja | Ja |
| Anmeldung | Ja | Ja |
| Praktikumsanzeigen ansehen | Ja | Ja |
| Unternehmensprofile ansehen | Ja | Ja |
| Eigenes Unternehmensprofil bearbeiten | Nein | Ja |
| Praktikumsanzeigen erstellen | Nein | Ja |
| Eigene Praktikumsanzeigen bearbeiten | Nein | Ja |
| Eigene Praktikumsanzeigen löschen | Nein | Ja |
| Fremde Praktikumsanzeigen bearbeiten | Nein | Nein |
| Fremde Praktikumsanzeigen löschen | Nein | Nein |

Unternehmen können ausschließlich ihre eigenen
Praktikumsanzeigen bearbeiten und löschen.


## 9. Projektstruktur

```text
Pflichtpraktikumssuche/
├── app.py
├── db.py
├── models.py
├── forms.py
├── values.py
├── anzeigen.py
├── database.db
├── requirements.txt
├── templates/
├── static/
├── docs/
├── .gitignore
└── README.md
```

| Datei / Verzeichnis | Beschreibung |
| --- | --- |
| `app.py` | Initialisierung der Anwendung und Definition der Routen |
| `db.py` | Initialisierung von Flask-SQLAlchemy |
| `models.py` | Datenbankmodelle und Beziehungen |
| `forms.py` | Formulare und Eingabevalidierung |
| `values.py` | Konstanten, Kategorien und Enumerationen |
| `anzeigen.py` | Backend-Logik zur Verwaltung von Praktikumsanzeigen |
| `database.db` | Lokale SQLite-Datenbank |
| `requirements.txt` | Benötigte Python-Abhängigkeiten |
| `templates/` | HTML- und Jinja2-Templates |
| `static/` | Statische Dateien und CSS |
| `docs/` | Projektdokumentation |
| `.gitignore` | Von der Versionsverwaltung ausgeschlossene Dateien |
| `README.md` | Installations- und Nutzungsanleitung |


## 11. Anwendung beenden

Der Flask-Server kann im Terminal mit folgender
Tastenkombination beendet werden:

```text
Ctrl + C
```

Anschließend kann die virtuelle Umgebung deaktiviert werden:

```bash
deactivate
```
