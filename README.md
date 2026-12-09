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

## 4. Abhängigkeiten installieren

Alle benötigten Python-Bibliotheken werden über die Datei
`requirements.txt` installiert.

```bash
pip install -r requirements.txt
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
- openapi-core


## 5. Externe Praktikumsanzeigen importieren

Praktify verwendet neben den direkt eingestellten
Praktikumsanzeigen externe Stellenangebote von Arbeitnow.
Damit diese in der Anwendung und über die REST-API verfügbar
sind, muss zunächst der Import ausgeführt werden.

```bash
python -m imports.arbeitnow
```
Die Ergebnisse werden in folgender Datei gespeichert:

```text
.tmp/arbeitnow.json
```

Der Import kann aufgrund der Anzahl der abzurufenden
Stellenangebote und der Zugriffsbeschränkungen der externen
API kurze Zeit in Anspruch nehmen. Wir empfehlen, den vollständigen Import abzuwarten,
bevor die Anwendung getestet wird. Ein API-Key ist für den verwendeten Arbeitnow-Endpunkt
nicht erforderlich.

### Anwendung ohne externe Stellenangebote testen

Falls Arbeitnow nicht erreichbar ist oder nur
die selbst implementierten Funktionen getestet werden
sollen, kann man die externe Datenquelle deaktivieren.

macOS und Linux:

```bash
export PRAKTIFY_ARBEITNOW_LOKAL=0
```

Windows (PowerShell):

```powershell
$env:PRAKTIFY_ARBEITNOW_LOKAL="0"
```


## 6. Anwendung starten

Die Webanwendung kann über folgenden Befehl gestartet werden:

```bash
flask run
```

Nach erfolgreichem Start ist die Anwendung im Browser unter
folgender Adresse erreichbar:

[http://127.0.0.1:5000](http://127.0.0.1:5000)


## 7. Datenbank

Die Anwendung verwendet eine lokale SQLite-Datenbank (`database.db`).

Die Datenbank speichert unter anderem:

- Benutzerkonten
- Unternehmensprofile
- Interne Praktikumsanzeigen
- Tätigkeitsbereiche
- Favoriten

Die Initialisierung der Datenbank erfolgt über die Anwendung, eine separate Installation eines Datenbankservers ist nicht notwendig.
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

| Funktion | Gäste | Studierende | Unternehmen |
| --- | --- | --- | --- |
| Registrierung | Ja | – | – |
| Anmeldung | Ja | – | – |
| Abmeldung | Nein | Ja | Ja |
| Startseite aufrufen | Ja | Ja | Ja |
| Praktikumsanzeigen ansehen | Ja | Ja | Ja |
| Praktikumsanzeigen suchen | Ja | Ja | Ja |
| Praktikumsanzeigen filtern | Ja | Ja | Ja |
| Praktikumsdetailseiten aufrufen | Ja | Ja | Ja |
| Unternehmensprofile ansehen | Ja | Ja | Ja |
| Externe Bewerbungslinks aufrufen | Ja | Ja | Ja |
| Eigenes Unternehmensprofil ansehen | Nein | Nein | Ja |
| Eigenes Unternehmensprofil bearbeiten | Nein | Nein | Ja |
| Eigene Praktikumsanzeigen verwalten | Nein | Nein | Ja |
| Praktikumsanzeigen erstellen | Nein | Nein | Ja |
| Eigene Praktikumsanzeigen bearbeiten | Nein | Nein | Ja |
| Eigene Praktikumsanzeigen löschen | Nein | Nein | Ja |
| Fremde Praktikumsanzeigen bearbeiten | Nein | Nein | Nein |
| Fremde Praktikumsanzeigen löschen | Nein | Nein | Nein |


## 14. Eigene REST-API

Die REST-API ermöglicht den strukturierten Abruf von
Anwendungsdaten im JSON-Format.

Sie ist unabhängig von der grafischen Benutzeroberfläche
nutzbar und erfordert keine Anmeldung.

### 14.1 Basis-URL

```text
http://127.0.0.1:5000/api
```

### 14.2 Verfügbare Endpunkte

| HTTP-Methode | Endpunkt | Beschreibung |
| --- | --- | --- |
| GET | `/api/kategorien/` | Alle Tätigkeitsbereiche abrufen |
| GET | `/api/praktika/` | Alle verfügbaren Praktikumsanzeigen abrufen |

Die REST-API ist auf lesende Zugriffe ausgerichtet.
Das Erstellen, Bearbeiten und Löschen von
Praktikumsanzeigen erfolgt über die Webanwendung.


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
