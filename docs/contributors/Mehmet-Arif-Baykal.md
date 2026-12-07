[← Contributors](README.md)

# Mehmet Arif Baykal

## Meta-Goals

1,0

### Personal goals

Ich strebe eine Note zwischen 1,0 und 1,3 an. Mein Vorwissen aus der objektorientierten Programmierung und Datenbanken möchte ich nun ganz praktisch auf Python und die Full-Stack-Entwicklung anwenden, um mit dem Team ein starkes Projekt abzuliefern.

Persönliche Ziele
Als angehender IT-Berater möchte ich lernen, die Brücke zwischen fachlichen Anforderungen und der technischen Code-Umsetzung zu schlagen. Mir ist wichtig, den kompletten Aufbau einer Web-App – vom Backend bis zum Frontend – wirklich zu begreifen.

Zudem will ich meine Fähigkeiten als Projektkoordinator ausbauen: Dazu gehört ein professioneller Git-Workflow und die praktische Erfahrung, wie man ein Entwicklerteam effizient organisiert und gemeinsam pragmatisch ans Ziel kommt.

## Eidesstattliche Erklärung

**Mehmet Arif Baykal 77206279775**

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

## Praktikumsdetailseite

Ich war für die Implementierung der Praktikumsdetailseite verantwortlich. Das Feature ermöglicht es Nutzer*innen, ein einzelnes Praktikum aus der Praktikumsübersicht auszuwählen und anschließend alle relevanten Informationen zur jeweiligen Praktikumsanzeige einzusehen.

Die Implementierung umfasst sowohl das Backend mit Flask und den Datenbankzugriff als auch die Darstellung im Frontend mithilfe von Jinja2-Templates. Zusätzlich wurden die Verlinkung von der Praktikumsübersicht zur Detailseite und eine Fehlerbehandlung für nicht vorhandene Praktika implementiert.

### Schritt-für-Schritt-Anleitung zur Überprüfung

1. Öffnen Sie die Praktikumsübersicht in der Anwendung.
2. Wählen Sie ein beliebiges Praktikum aus.
3. Klicken Sie auf den Link zur Detailseite.
4. Die Detailseite zeigt die gespeicherten Informationen der jeweiligen Praktikumsanzeige an, darunter Titel, Unternehmensname, Tätigkeitsbereich, Standort, Stellenbeschreibung, Anforderungen, Arbeitsmodell, Praktikumsbeginn, Dauer, Vergütung und Bewerbungslink.
5. Über den Bewerbungslink können Nutzer*innen zur entsprechenden Bewerbungsseite gelangen, sofern ein Link hinterlegt ist.
6. Testen Sie die Fehlerbehandlung, indem Sie eine nicht vorhandene Praktikums-ID in der URL aufrufen. In diesem Fall wird eine verständliche 404-Fehlerseite angezeigt.

### Eigentumsnachweise

| **Aktivitäten** | **Beweis, z. B. git Commits** | **Verwendete Quellen** |
|---|---|---|
| Implementierung einer dynamischen Flask-Route zum Abrufen eines Praktikums anhand seiner ID | [bc12452](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/bc12452) | [HWR FS-WD Tutorial](https://hwrberlin.github.io/fswd/), Flask-Routing und Datenbankabfragen |
| Implementierung der Praktikumsdetailseite zur Darstellung aller gespeicherten Informationen einer Anzeige | [bc12452](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/bc12452) | HWR-FS-WD-Tutorial, Jinja2-Templates und `render_template()` |
| Ergänzung von Links in der Praktikumsübersicht zur jeweiligen Detailseite | [bc12452](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/bc12452) | HWR-FS-WD-Tutorial, Flask `url_for()` |
| Implementierung einer Fehlerbehandlung für nicht vorhandene Praktika mit HTTP 404 | [bc12452](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/bc12452) | HWR-FS-WD-Tutorial, Flask-Fehlerbehandlung |
| Erstellung einer verständlichen 404-Fehlerseite mit Rückweg zur Praktikumsübersicht | [bc12452](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/bc12452) | Bestehende Projektstruktur und Jinja2-Templates |


---
## Portfolio Ownership

Ich übernehme Portfolio **A** in unserem **4-Personen-Team**.

Meine Verantwortung umfasst die Koordination des Discovery Process
sowie die Planung, Integration und Überprüfung der REST API.
Dabei stelle ich sicher, dass die Beiträge aller Teammitglieder
aufeinander abgestimmt sind und ein konsistentes Gesamtergebnis bilden.

| Portfolio Task | Proof |
| --- | --- |
| **Discovery Process** | |
| Plan discovery activities | *08.11.2026* Koordination der Zielgruppenanalyse und Planung geeigneter Methoden zur Untersuchung der Probleme von Studierenden bei der Pflichtpraktikumssuche. | [Product Discovery](https://github.com/mpahlkeee/Pflichtpraktikumssuche/tree/main/docs/product-discovery) |
| Maintain discovery evidence | *08.11.2026* Koordination der Sammlung und Dokumentation von Rechercheergebnissen, Nutzerfeedback und weiteren Erkenntnissen innerhalb des Teams. [Discovery Material](https://github.com/mpahlkeee/Pflichtpraktikumssuche/tree/main/docs/product-discovery/material) |
| | *30.11.2026:* Besprechung der Usability-Tests zur Anmeldung und Registrierung durch das Team. [Testing Material](https://github.com/mpahlkeee/Pflichtpraktikumssuche/tree/main/docs/product-discovery/material/04-te) |
| Identify discovery gaps | *10.11.2026* Identifikation offener Fragestellungen und Überprüfung, welche Annahmen über die Zielgruppe durch tatsächliche Erkenntnisse gestützt werden. |
| **API** | |
| Define the API purpose | *07.12.2026:* Auseinandersetzung mit der Unterscheidung zwischen der Integration externer Stellenanzeigen und der Bereitstellung einer eigenen REST API. |
| Integrate API behavior | *07.12.2026:* Abstimmung der API mit dem bestehenden Datenmodell und der Geschäftslogik. Sicherstellung einheitlicher JSON-Antworten, HTTP-Statuscodes und Fehlerbehandlungen. |
| Verify API readiness | xxx.2026 Überprüfung der implementierten API-Endpunkte anhand erfolgreicher und fehlerhafter Anfragen. Sicherstellung der Funktionsfähigkeit in der finalen Version der Anwendung. |
---

## Design Decisions that I led

- [02: Filterbasierte Praktikumssuche und vereinfachtes Nutzerprofil](../design-decisions/dd-02.md)
- [11: Zentralisierte HTTP-404-Fehlerbehandlung](../design-decisions/dd-11.md)
- [12: Öffentlicher Zugriff auf Praktikumsdetailseiten](../design-decisions/dd-12.md)

---

## AI Directory

| AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
|---|---|---|---|
| ChatGPT | Unterstützung beim Verständnis der Funktionsweise von Flask-Routen und der Verbindung zwischen Datenbank und Website | `app.py`, `models.py` | ChatGPT wurde verwendet, um die Funktionsweise von Flask-Routen und Datenbankabfragen besser zu verstehen. **Prompt:** „Erkläre mir, wie Flask-Routen funktionieren und wie ich in meiner Flask-Anwendung einen Datensatz anhand seiner ID aus der Datenbank abrufen kann. Erkläre die einzelnen Schritte verständlich, ohne den Code für mich zu schreiben.“ |
| ChatGPT | Unterstützung beim Verständnis von Jinja2 und dynamischer Darstellung von Daten | `templates/praktika.html`, `templates/praktikum_detail.html` | ChatGPT wurde genutzt, um zu verstehen, wie Daten aus Flask an HTML-Templates übergeben und dort dynamisch dargestellt werden. **Prompt:** „Erkläre mir, wie Jinja2 in Flask funktioniert und wie ich Daten aus einer Python-Route in einem HTML-Template anzeigen kann.“ |
| ChatGPT | Unterstützung beim Verständnis der Fehlerbehandlung in Flask | `app.py`, `templates/404.html` | ChatGPT erklärte die Bedeutung von HTTP-Fehlercodes und die Fehlerbehandlung bei nicht vorhandenen Datensätzen. **Prompt:** „Wie kann ich in Flask mit einer nicht vorhandenen Datenbank-ID umgehen? Erkläre mir, was ein 404-Fehler bedeutet und wie ich ihn verständlich für Nutzer darstellen kann.“ |
| ChatGPT | Unterstützung beim Verständnis von Git und GitHub | Git, GitHub, Feature-Branch und Pull Request | ChatGPT wurde verwendet, um den Git-Workflow besser zu verstehen und die eigenen Änderungen über einen Feature-Branch und Pull Request in den Hauptbranch zu integrieren. **Prompt:** „Erkläre mir Schritt für Schritt, wie ich meinen Feature-Branch auf GitHub hochlade, einen Pull Request erstelle und die Änderungen anschließend in den Main-Branch merge.“ |

