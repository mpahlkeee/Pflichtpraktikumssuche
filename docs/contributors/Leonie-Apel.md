[← Contributors](README.md)

# Leonie Apel

## Meta-Goals

### Target grade

Ich strebe die Note 1,3 an. Ich erwarte keine 1,0, da ich zu ersten Mal die Programme, sowie Python nutze. Ich bin aber zuversichtlich, dass wir uns gut einarbeiten können.

### Personal goals

Ich möchte die Grundlagen der Full-Stack-Webentwicklung kennenlernen und verstehen, wie Frontend, Backend und Datenbanken zusammenarbeiten. Dabei möchte ich praktische Erfahrungen in der Entwicklung von Webanwendungen sammeln und nachvollziehen, wie diese aufgebaut sind und funktionieren.

Ein besonderer Schwerpunkt liegt für mich auf dem Umgang mit Git und Github. Ich möchte lernen, Versionskontrolle sicher anzuwenden, Änderungen nachzuverfolgen, Branches zu erstellen und mit anderen Personen gemeinsam an Projekten zu arbeiten. Mein Ziel ist es, Git und GitHub auch in zukünftigen Projekten selbstständig und sicher einsetzen zu können.

Auch wenn ich später  nicht direkt in der Full-Stack-Entwicklung arbeiten möchte, halte ich es für wichtig, die grundlegenden Prinzipien der Webentwicklung zu verstehen. Dadurch möchte ich mein technisches Verständnis erweitern, meine Programmierkenntnisse vertiefen und besser nachvollziehen können, wie Softwareprojekte strukturiert und umgesetzt werden.


---

## Eidesstattliche Erklärung

**[Leonie Apel, Matrikelnr.: 77207691939]**

Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß der Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß der geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert. 

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

- Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten - einschließlich KI-generierte Inhalte - ohne Quellenangabe;
- Die nicht vollständige Offenlegung genutzter KI-Systeme;
- Jegliche Nutzung von Agentic AI.

Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.

---
## Vertical Feature Ownership

### Erstellung und Verwaltung von Praktikumsanzeigen

Unternehmen können eigenständig Pflichtpraktikumsanzeigen auf unserer Plattform erstellen, bearbeiten und löschen. Dadurch wird das Angebot der über die API eingebundenen Stellenanzeigen ergänzt.

Das Feature umfasst die Implementierung der Backend-Logik, die Datenbankanbindung, die Erstellung der Benutzeroberflächen, die Validierung der Eingaben sowie die Überprüfung der Zugriffsberechtigungen.

Zusätzlich wurden einheitliche BWL-spezifische Tätigkeitsbereiche definiert und zentral hinterlegt, um eine konsistente Kategorisierung der Praktikumsanzeigen zu ermöglichen.

#### Step-by-Step Walkthrough

1. Als Unternehmen anmelden.
2. Über die Navigation „Meine Anzeigen“ aufrufen.
3. Eine neue Praktikumsanzeige erstellen.
4. Die erforderlichen Angaben ausfüllen.
5. Einen vordefinierten Tätigkeitsbereich auswählen.
6. Die Praktikumsanzeige speichern.
7. Die erstellte Anzeige unter „Meine Anzeigen“ aufrufen.
8. Eine bestehende Anzeige bearbeiten und die Änderungen speichern.
9. Eine bestehende Anzeige löschen.

Unternehmen können ausschließlich ihre eigenen Praktikumsanzeigen bearbeiten und löschen. Der Standort ist auf Berlin beschränkt.

### Erstellung und Verwaltung von Unternehmensprofilen

Unternehmen verfügen über ein öffentlich zugängliches Unternehmensprofil, auf dem der Unternehmensname, eine optionale Unternehmensbeschreibung sowie alle selbst veröffentlichten Praktikumsanzeigen dargestellt werden.

Unternehmen können ihr eigenes Profil bearbeiten und ihre Unternehmensinformationen aktualisieren. Der Unternehmensname wird über die bestehende Datenbankbeziehung automatisch in den zugehörigen Praktikumsanzeigen übernommen. Dadurch wird eine redundante Speicherung vermieden.

Das Feature umfasst die Implementierung der Backend-Logik, die Nutzung bestehender Datenbankbeziehungen, die Erstellung der Benutzeroberflächen, die Eingabevalidierung sowie die Überprüfung der Zugriffsberechtigungen.

Zusätzlich wurde die bestehende Anzeigenverwaltung erweitert, sodass der aktuelle Unternehmensname unter dem jeweiligen Anzeigentitel dargestellt wird.

#### Step-by-Step Walkthrough

1. Als Unternehmen anmelden.
2. Über die Navigation „Unternehmensprofil“ aufrufen.
3. Das eigene Unternehmensprofil und die veröffentlichten Praktikumsanzeigen einsehen.
4. „Profil bearbeiten“ auswählen.
5. Den Unternehmensnamen bearbeiten.
6. Optional eine Unternehmensbeschreibung hinzufügen, bearbeiten oder entfernen.
7. Die Änderungen speichern.
8. Das aktualisierte Unternehmensprofil einsehen.
9. Unter „Meine Anzeigen“ die automatische Übernahme des aktualisierten Unternehmensnamens überprüfen.

Unternehmensprofile sind öffentlich zugänglich, können jedoch ausschließlich durch das jeweils zugehörige Unternehmenskonto bearbeitet werden. Der Unternehmensname ist verpflichtend, während die Unternehmensbeschreibung optional ist.

Die Verlinkung von der Praktikumsdetailseite zum Unternehmensprofil erfolgt zu einem späteren Zeitpunkt. Die öffentliche Praktikumsübersicht bleibt unverändert.

### Activities and Proof

| Activities | Proof, e.g., git commits | Sources used |
|---|---|---|
| Implementierung der Erstellung, Bearbeitung und Löschung von Praktikumsanzeigen (CRUD) | [a7a6f36](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/a7a6f36) | [Flask Documentation](https://flask.palletsprojects.com/en/stable/) |
| Datenbankanbindung und Speicherung der Praktikumsanzeigen | [a7a6f36](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/a7a6f36) | [Flask-SQLAlchemy Documentation](https://flask-sqlalchemy.palletsprojects.com/en/stable/) |
| Erstellung der Benutzeroberflächen zur Anzeigenverwaltung | [a7a6f36](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/a7a6f36) | [Bootstrap Documentation](https://getbootstrap.com/docs/5.3/) |
| Implementierung der Eingabevalidierung und Zugriffsberechtigungen für Praktikumsanzeigen | [a7a6f36](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/a7a6f36) | – |
| Definition und Zentralisierung BWL-spezifischer Tätigkeitsbereiche | [a7a6f36](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/a7a6f36) | ChatGPT (siehe AI Directory) |
| Anpassung der `.gitignore` | [a7a6f36](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/a7a6f36) | – |
| Dokumentation der KI-Nutzung im AI Directory | [c7ddc59](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/c7ddc59) | – |
| Integration der Anzeigenverwaltung in den Main-Branch | [3fa2dd8](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/3fa2dd8), [Pull Request #3](https://github.com/mpahlkeee/Pflichtpraktikumssuche/pull/3) | – |
| Implementierung der Backend-Logik und Flask-Routen für die Anzeige und Bearbeitung von Unternehmensprofilen | [2853dc5](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/2853dc5) | [HWR – Full Stack Web Development](https://hwrberlin.github.io/fswd/) |
| Nutzung bestehender Datenbankbeziehungen zur automatischen Zuordnung der Praktikumsanzeigen zu Unternehmensprofilen | [2853dc5](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/2853dc5) | [HWR – Full Stack Web Development](https://hwrberlin.github.io/fswd/) |
| Erstellung der Benutzeroberflächen für Unternehmensprofile und Profilbearbeitung | [2853dc5](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/2853dc5) | [HWR – Full Stack Web Development](https://hwrberlin.github.io/fswd/) |
| Erweiterung der Navigation um den Menüpunkt „Unternehmensprofil“ | [2853dc5](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/2853dc5) | – |
| Erweiterung der Anzeigenverwaltung um den automatisch übernommenen Unternehmensnamen | [2853dc5](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/2853dc5) | – |
| Integration der Unternehmensprofile in den Main-Branch | [5517b58](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/5517b58), [Pull Request #4](https://github.com/mpahlkeee/Pflichtpraktikumssuche/pull/4) | – |

---

## Portfolio Ownership

Ich übernehme Portfolio **D** in unserem **4-Personen-Team**.

Meine Verantwortung besteht darin, die teamübergreifende Konsistenz der Produktregeln sicherzustellen, die Qualität und Vollständigkeit der gemeinsamen Projektdokumentation zu koordinieren und die finale Abgabe des Projekts vorzubereiten.

Dabei unterstütze ich die Integration der einzelnen Vertical Features in eine gemeinsame Anwendungsstruktur und achte darauf, dass technische Implementierung, fachliche Anforderungen und Projektdokumentation aufeinander abgestimmt sind.

## Portfolio Ownership

Ich übernehme Portfolio **D** in unserem **4-Personen-Team**.

Meine Verantwortung besteht darin, die teamübergreifende Konsistenz der Produktregeln sicherzustellen, die Qualität und Vollständigkeit der gemeinsamen Projektdokumentation zu koordinieren und die finale Abgabe des Projekts vorzubereiten.

Dabei unterstütze ich die Integration der einzelnen Vertical Features in eine gemeinsame Anwendungsstruktur und achte darauf, dass technische Implementierung, fachliche Anforderungen und Projektdokumentation aufeinander abgestimmt sind.

| Portfolio Task | Proof |
|---|---|
| **Product Rules** | |
| Identify shared product rules | *19.11.2026:* Abstimmung gemeinsamer Produktregeln hinsichtlich der Benutzerrollen, der Erstellung eigener Praktikumsanzeigen durch Unternehmen und der ursprünglichen geografischen Beschränkung auf Berlin. Dokumentation der Entscheidung zur Erstellung von Unternehmensanzeigen. [da65195](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/da65195) |
| | *24.–25.11.2026:* Festlegung einheitlicher Tätigkeitsbereiche für Praktikumsanzeigen als Grundlage für die Anzeigenerstellung sowie die Such- und Filterfunktionen. Integration der Kategorien in die zentrale Anwendungsstruktur. [a7a6f36](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/a7a6f36) |
| Integrate domain behavior | *25.11.2026:* Abstimmung und Integration der Produktregeln zwischen Benutzerverwaltung, Anzeigenverwaltung, Formularen und Datenmodell. [a7a6f36](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/a7a6f36) |
| | *07.12.2026:* Überarbeitung des gemeinsamen Datenmodells und Anpassung der davon abhängigen Geschäftslogik. Entfernung nicht mehr benötigter Datenfelder und Erstellung einer SQL-Migration. [9d756a5](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/9d756a5) |
| | *07.12.2026:* Übergreifendes Refactoring der Geschäftslogik zur Reduzierung redundanter Implementierungen und zur Vereinheitlichung der Verarbeitung von Anfragen, Formularen und Praktikumsanzeigen. [6976071](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/6976071) |
| Align HTML and API behavior | *07.12.2026:* Implementierung der REST-API einschließlich OpenAPI-Spezifikation sowie Validierung der HTTP-Anfragen und -Antworten. [a547ec0](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/a547ec0) |
| | *07.12.2026:* Vereinheitlichung der gemeinsamen Geschäftslogik zwischen HTML-Routen, REST-API, Anzeigenverwaltung und Formularverarbeitung, um redundante und potenziell widersprüchliche Implementierungen zu vermeiden. [6976071](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/6976071) |
| | *08.12.2026:* Überarbeitung der REST-API und Integration der API-Endpunkte in die zentrale Anwendungsstruktur. [2ae44b3](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/2ae44b3) |
| **Documentation Quality** | |
| Maintain documentation structure | *29.10.2026:* Vereinheitlichung der Struktur und Formatierung der Contributor Pages. [9eff48c](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/9eff48c), [bfe6493](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/bfe6493) |
| | *02.11.2026:* Überarbeitung der Struktur der Value Proposition und Korrektur der Zuordnung von Dokumentationsinhalten innerhalb der Product Discovery. [997cf4b](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/997cf4b), [429129a](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/429129a) |
| | *09.11.2026:* Überarbeitung der Design-Challenge-Dokumentation sowie strukturierte Ablage und Verlinkung der Recherche- und Brainstorming-Materialien innerhalb der vorgesehenen Ordnerstruktur. [a7647de](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/a7647de), [dc95544](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/dc95544), [9ab7fc4](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/9ab7fc4) |
| | *05.12.2026:* Überprüfung der gemeinsamen Dokumentationsstruktur hinsichtlich der vorgegebenen Markdown-Dateien, Ordnerstruktur und internen Verlinkungen. |
| | *07.12.2026:* Aktualisierung der zentralen Design-Decision-Übersicht, Ergänzung fehlender Einträge und Korrektur interner Verlinkungen. [7174c61](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/7174c61), [656adfb](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/656adfb), [6d3da63](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/6d3da63) |
| Coordinate documentation quality | *29.11.2026:* Ausarbeitung der gemeinsamen Datenmodell-Dokumentation und Abgleich mit der tatsächlichen Implementierung hinsichtlich der Entitäten, Attribute und Beziehungen. [f9f591e](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/f9f591e) |
| | *30.11.2026:* Dokumentation des Usability-Tests für Login und Registrierung sowie der daraus abgeleiteten Anpassungen. Ergänzung entsprechender Vorher-Nachher-Nachweise. [665bb78](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/665bb78), [695f4a7](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/695f4a7), [4388d64](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/4388d64) |
| | *07.–08.12.2026:* Sicherstellung der inhaltlichen Konsistenz zwischen Value Proposition, Design Challenge, Target Users + Problems, Solution Elements und Projektbeschreibung nach der Erweiterung des geografischen Anwendungsumfangs von Berlin auf ganz Deutschland. [d64ed5d](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/d64ed5d), [cbb5478](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/cbb5478), [edd72e0](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/edd72e0), [13531c4](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/13531c4), [d025f15](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/d025f15) |
| Review design decisions | *06.12.2026:* Überprüfung der gemeinsamen Design Decisions hinsichtlich der vorgegebenen Struktur, nachvollziehbarer Entscheidungsbegründungen, der Bewertung möglicher Alternativen sowie der Vollständigkeit und Qualität der zugehörigen Referenzen. [Design Decisions](https://github.com/mpahlkeee/Pflichtpraktikumssuche/tree/main/docs/design-decisions) |
| | *08.12.2026:* Abschließende Überprüfung der zuvor überarbeiteten Design Decisions und ihrer Referenzen. Nachweise der Änderungen vom 07.–08.12.2026: [DD-01](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/435c16b), [DD-02](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/145be78), [DD-03](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/af9ba68), [DD-05](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/7635e1e), [DD-06](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/a82cc6e), [DD-07](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/5642f17), [DD-08](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/901da7e), [DD-09](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/a3a4030), [DD-10](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/33adf48), [DD-11](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/4f65542), [DD-12](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/f138bd1), [DD-13](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/59ffd5e), [DD-14](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/6405f27). |
| Verify contribution documentation | *08.12.2026:* Überprüfung der Contribution Pages aller vier Teammitglieder hinsichtlich der vollständigen Beschreibung ihrer Vertical Features, Portfolio-Aufgaben, Design Decisions und entsprechender Nachweise. [Lea](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/715c6fc), [Maja](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/9c83439), [Mehmet](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/84adc87), [Mehmet – weitere Anpassungen](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/be76d86), [Leonie](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/3e0cfd6), [Contributors](https://github.com/mpahlkeee/Pflichtpraktikumssuche/tree/main/docs/contributors) |
| **Repository Delivery** | |
| Coordinate release identification | *05.12.2026:* Abstimmung mit allen Teammitgliedern hinsichtlich noch ausstehender Implementierungs- und Dokumentationsaufgaben. |
| | *XX.12.2026:* Abschließende Überprüfung, ob alle relevanten Features und Dokumentationsänderungen in den Main-Branch integriert wurden. |
| |
| Verify readme instructions | *07.12.2026:* Ausarbeitung einer einheitlichen und ausführlichen Installations- und Startanleitung für das gesamte Projekt, damit externe Personen die Anwendung selbstständig einrichten und ausführen können. [f67ee71](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/f67ee71), [README](https://github.com/mpahlkeee/Pflichtpraktikumssuche/blob/main/README.md) |
| | *xxx.2026:* Aktualisierung der Projektbeschreibung entsprechend dem erweiterten Anwendungsumfang und der aktuellen Ausrichtung von Praktify.|
| | *XX.12.2026:* Überprüfung der vollständigen Installationsanleitung durch einen Test in einer neuen lokalen Umgebung. |
---

## Design Decisions that I led

- [03: Eigene Stellenanzeigen für Unternehmen](https://github.com/mpahlkeee/Pflichtpraktikumssuche/blob/main/docs/design-decisions/dd-03.md)
- [06: Mehrstufige Datenvalidierung](https://github.com/mpahlkeee/Pflichtpraktikumssuche/blob/main/docs/design-decisions/dd-06.md)
- [14: Gestaltung des Registrierungsprozesses](https://github.com/mpahlkeee/Pflichtpraktikumssuche/blob/main/docs/design-decisions/dd-14.md)
---

## AI Directory

| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| --- | --- | --- | --- | --- |
| 01 | ChatGPT | Identifikation, Strukturierung und Kategorisierung relevanter Tätigkeitsbereiche für BWL-Pflichtpraktika | `values.py`, Tätigkeitskategorien, Filterkriterien und API-Suchbegriffe | ChatGPT wurde zur Sammlung und Systematisierung relevanter betriebswirtschaftlicher Tätigkeitsbereiche eingesetzt. Zusätzlich wurden passende Suchbegriffe und Synonyme für die Zuordnung externer Praktikumsanzeigen vorgeschlagen. Die Ergebnisse dienten als Grundlage für die Definition einheitlicher Tätigkeitskategorien und Filtermöglichkeiten. Prompt: „Welche Tätigkeitsbereiche gibt es für BWL-Praktika? Erstelle mir eine Liste mit relevanten Begriffen.“ |
| 02 | ChatGPT | Statische Codeüberprüfung und Identifikation möglicher Fehler und veralteter Codebestandteile | `app.py`, `db.py`, `models.py`, `anzeigen.py`, `forms.py`, HTML-Templates, `requirements.txt` | Unterstützung bei der Überprüfung der bisherigen Implementierung auf Inkonsistenzen zwischen Datenbankmodellen, Formularen, Flask-Routen und Templates. Bereitstellung von Terminalbefehlen zur Identifikation veralteter Datenbankabfragen, Formularfeldnamen und JavaScript-Implementierungen. Identifikation eines fehlerhaften Template-Dateinamens anhand der Git-Ausgabe. Es wurden keine automatisierten Funktionstests durchgeführt. |
| 03 | ChatGPT | Unterstützung bei der Versionsverwaltung mit Git und Optimierung der Projektkonfiguration | `.gitignore`, Git-Repository, Branch `feature/anzeigenverwaltung` | Unterstützung bei der Interpretation von Terminalausgaben und der Überprüfung geänderter, gelöschter und neu erstellter Dateien. Generierung einer erweiterten `.gitignore` zum Ausschluss von Python-Cache-Dateien, virtuellen Umgebungen und sensiblen Konfigurationsdateien. Beratung zum Umgang mit lokalen Änderungen an der gemeinsam verwalteten SQLite-Datenbank und zur Vorbereitung des Commits. Die Terminalbefehle wurden eigenständig ausgeführt. |
| 04 | ChatGPT | Unterstützung bei der Überprüfung der Funktionalitäten | Unternehmensprofil und Anzeigenverwaltung | Empfehlung zur Überprüfung des öffentlichen Profilzugriffs, der Bearbeitungsberechtigungen, der Pflichtfelder, der optionalen Beschreibung und der automatischen Aktualisierung des Unternehmensnamens in den Praktikumsanzeigen. Prompt: „Welche Funktionen und Zugriffsberechtigungen sollte ich nach der Implementierung des Unternehmensprofils überprüfen?“ |
