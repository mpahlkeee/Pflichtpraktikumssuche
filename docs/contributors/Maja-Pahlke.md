[← Contributors](README.md)

# Maja Pahlke

## Meta-Goals

1,0

### Personal goals

Mein Ziel ist es, im Modul Full-Stack Web Development ein fundiertes Verständnis für die Entwicklung einer vollständigen Webanwendung zu erlangen und dieses Wissen praktisch anzuwenden.

* Meine Kenntnisse in Python, Flask, HTML und CSS erweitern.
* Lernen, wie Frontend, Backend und Datenbank innerhalb einer Webanwendung zusammenarbeiten.
* Erfahrungen mit der Zusammenarbeit über Git und GitHub sammeln.
* Technische Entscheidungen treffen und dokumentieren.
* Eigenständig Verantwortung für die Entwicklung und Umsetzung eines vollständigen Features übernehmen.

## Eidesstattliche Erklärung

**[Maja Pahlke, Matrikelnr.: 77208703644]**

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

### Grundlegende Flask-Anwendung und Datenbankanbindung

Ich habe an der grundlegenden Einrichtung unserer Flask-Anwendung und der Anbindung der Datenbank gearbeitet.

Dabei wurden die benötigten Strukturen geschaffen, um die verschiedenen Funktionen unserer Plattform innerhalb einer gemeinsamen Anwendung bereitzustellen.

Die Flask-Anwendung bildet die Grundlage für die Verarbeitung von Benutzeranfragen, die Navigation zwischen den einzelnen Seiten sowie den Zugriff auf die gespeicherten Daten.

### Filterfunktionen

Studierende können die verfügbaren Praktikumsanzeigen nach verschiedenen Kriterien filtern. Neben ausdrücklich ausgeschriebenen Pflichtpraktika werden auch allgemeine Praktikumsangebote berücksichtigt, sofern sie den Anforderungen unserer Plattform entsprechen. Dadurch wird die Suche nach passenden Praktikumsstellen erleichtert.

Das Feature umfasst die Implementierung der Backend-Logik, die Anpassung der Benutzeroberfläche sowie die Verarbeitung der Filteroptionen über GET-Parameter.

Neben den vorgegebenen Tätigkeitsbereichen wurden Filtermöglichkeiten für Standort, Vergütung, Arbeitsmodell, Praktikumsdauer und Beginn umgesetzt.

Bei der Filterung werden mehrere ausgewählte Kriterien miteinander kombiniert, sodass nur Praktikumsanzeigen angezeigt werden, die den gewählten Bedingungen entsprechen. Die ausgewählten Filter bleiben nach dem Absenden des Formulars erhalten und können über die Zurücksetzen-Funktion entfernt werden.

Fehlende Informationen werden nicht automatisch durch angenommene Werte ersetzt. Ist beispielsweise keine Vergütung angegeben, wird die Anzeige bei einer gezielten Suche nach vergüteten oder unvergüteten Praktika nicht berücksichtigt. Ohne entsprechenden Vergütungsfilter kann sie weiterhin angezeigt werden.
 
#### Step-by-Step Walkthrough

1. Über die Navigation die Praktikumssuche aufrufen.
2. Einen Tätigkeitsbereich auswählen.
3. Weitere Filteroptionen wie Vergütung, Arbeitsmodell oder Praktikumsdauer auswählen.
4. Die Suche ausführen.
5. Die gefilterten Praktikumsanzeigen einsehen.
6. Eine Praktikumsanzeige öffnen und die Details betrachten.
7. Zur Praktikumssuche zurückkehren.
8. Die Filter zurücksetzen, um wieder alle verfügbaren Anzeigen anzuzeigen.

### Anbindung externer Stellenangebote über die Arbeitnow-API

Über die Arbeitnow-API werden externe Stellenangebote für die Praktikumssuche bereitgestellt. Dadurch wird das Angebot der direkt von Unternehmen veröffentlichten Praktikumsanzeigen ergänzt.

Das Feature umfasst die technische Anbindung der API, die Verarbeitung der zurückgegebenen Daten sowie die Integration eines Importmoduls in die bestehende Anwendung.

Bei der Umsetzung wurde berücksichtigt, dass die API auch Stellenangebote zurückgibt, die nicht den Anforderungen unserer Plattform entsprechen. Daher ist eine Überprüfung und Filterung der externen Angebote notwendig.

Zusätzlich wurde die Zuordnung externer Stellenangebote zu den zentral definierten Tätigkeitsbereichen untersucht, um eine einheitliche Darstellung der Praktikumsanzeigen zu ermöglichen.

Vor der Implementierung wurden verschiedene kostenfreie APIs untersucht. Dabei zeigte sich, dass einige Schnittstellen keine oder nur wenige geeignete Praktikumsanzeigen lieferten. Um den Entwicklungsaufwand überschaubar zu halten, entschieden wir uns für die Anbindung einer einzelnen API. Bei der anschließenden Überprüfung der Arbeitnow-Ergebnisse stellte sich heraus, dass die ursprüngliche Beschränkung auf Berlin zu wenige passende Angebote lieferte. Deshalb wurde der Suchbereich auf Deutschland erweitert.

Bei weiteren Tests stellte sich heraus, dass die ursprüngliche Beschränkung auf ausdrücklich erkannte Pflichtpraktika ebenfalls zu wenige Ergebnisse lieferte. Deshalb wurde die Importlogik angepasst, sodass auch allgemeine Praktika berücksichtigt werden, sofern sie den festgelegten betriebswirtschaftlichen Tätigkeitsbereichen entsprechen.

Zusätzlich wurde die Standortprüfung angepasst, um auch Remote-Praktika mit einem erkennbaren deutschen Standort berücksichtigen zu können.

Bei der Überprüfung der importierten Anzeigen wurden außerdem Werkstudentenstellen festgestellt, die fälschlicherweise als Praktika erkannt wurden. Deshalb wurde eine zusätzliche Prüfung des Stellentitels eingeführt, um solche Angebote auszuschließen.

#### Step-by-Step Walkthrough

1. Die Praktikumssuche aufrufen.
2. Die verfügbaren Praktikumsanzeigen einsehen.
3. Einen Tätigkeitsbereich auswählen.
4. Die Suchergebnisse überprüfen.
5. Eine Praktikumsanzeige öffnen und die verfügbaren Informationen betrachten.

Da die Arbeitnow-API nicht für jedes Stellenangebot alle benötigten Informationen bereitstellt, werden fehlende Angaben bei der Verarbeitung berücksichtigt. Nicht vorhandene Daten werden weggelassen, anstatt sie durch erfundene oder unzutreffende Werte zu ersetzen. Dadurch werden ausschließlich tatsächlich verfügbare Informationen angezeigt und die Darstellung der Stellenangebote bleibt nachvollziehbar.

### Startseite 

Die Startseite dient als zentraler Einstiegspunkt unserer Anwendung und ermöglicht den Zugriff auf die wichtigsten Funktionen der Plattform.

Das Feature umfasst die Erstellung der Startseite sowie die Implementierung der benötigten Navigationsrouten innerhalb der Flask-Anwendung.

Die Navigation berücksichtigt die unterschiedlichen Benutzerrollen von Studierenden, Unternehmen und nicht angemeldeten Besuchern. Dadurch sollen die jeweils relevanten Funktionen übersichtlich und nachvollziehbar erreichbar sein.

Zusätzlich wurden die bestehenden Zugriffsbeschränkungen überprüft, insbesondere für Funktionen, die ausschließlich Unternehmen zur Verfügung stehen.

#### Step-by-Step Walkthrough

1. Die Anwendung ohne Anmeldung öffnen.
2. Die Startseite und die verfügbaren Navigationsmöglichkeiten ansehen.
3. Über die Navigation zur Praktikumssuche wechseln.
4. Als Studierende anmelden und die verfügbaren Funktionen überprüfen.
5. Abmelden und als Unternehmen anmelden.
6. Die Navigation für Unternehmen ansehen.
7. Die Funktion „Praktikum anbieten“ aufrufen.
8. Die rollenabhängigen Zugriffsbeschränkungen überprüfen.

Die Navigation richtet sich nach der jeweiligen Benutzerrolle.

### Activities and Proof

| Activities | Proof, e.g., git commits | Sources used |
|---|---|---|
| Einrichtung der Flask-Anwendung und Datenbankanbindung | `b3387e8` | [HWR – Full Stack Web Development](https://hwrberlin.github.io/fswd/) |
| Implementierung der Praktikumssuche mit kategoriebasierten Filterfunktionen | `9218796` | [HWR – Full Stack Web Development](https://hwrberlin.github.io/fswd/) |
| Umsetzung der Filterung über GET-Parameter | `9218796` | [HWR – Full Stack Web Development](https://hwrberlin.github.io/fswd/)|
| Erstellung und Anpassung der Benutzeroberfläche für die Praktikumssuche | `9218796` | [HWR – Full Stack Web Development](https://hwrberlin.github.io/fswd/) |
| Implementierung zusätzlicher Filtermöglichkeiten für Vergütung, Arbeitsmodell und Praktikumsdauer | `9218796` | [HWR – Full Stack Web Development](https://hwrberlin.github.io/fswd/) |
| Korrektur der Filterung nach dem genauen Praktikumsbeginn | `1efd02b` | [HWR – Full Stack Web Development](https://hwrberlin.github.io/fswd/) |
| Implementierung der Arbeitnow-API-Anbindung | `137b616` | [Arbeitnow-API-Dokumentation](https://documenter.getpostman.com/view/18545278/UVJbJdKh), [HWR – Full Stack Web Development](https://hwrberlin.github.io/fswd/) |
| Ergänzung des fehlenden Arbeitnow-Importmoduls | `b6623a1` | [Arbeitnow-API-Dokumentation](https://documenter.getpostman.com/view/18545278/UVJbJdKh) |
| Implementierung der Startseite | `6fa9b9b` | [HWR – Full Stack Web Development](https://hwrberlin.github.io/fswd/)|
| Implementierung der Navigationsrouten | `6c26c7a` | [HWR – Full Stack Web Development](https://hwrberlin.github.io/fswd/)|
| Erweiterung der Arbeitnow-Importfilter zur Berücksichtigung allgemeiner Praktika | `8c35aff` |
| Anpassung der Standortprüfung zur Berücksichtigung von Remote-Praktika mit deutschem Standort | `8c35aff` |
| Ergänzung einer Prüfung zum Ausschluss von Werkstudentenstellen | `8337292` |
| Überprüfung der angepassten Importlogik | `8c35aff`, `8337292` | 

---

## Portfolio Ownership

Ich übernehme in unserem vierköpfigen Team **Portfolio A** und bin damit für die Bereiche **Discovery Process** und **API** verantwortlich.

Im Bereich Discovery Process achte ich darauf, dass die Recherche und die Untersuchung der Nutzerprobleme nachvollziehbar durchgeführt und dokumentiert werden. Dazu gehören die Planung der Recherche, die Überprüfung der gesammelten Informationen sowie die Identifikation von offenen Fragen und unzureichend belegten Annahmen.

Im Bereich API bin ich dafür verantwortlich, dass die API-Anbindung einen nachvollziehbaren Zweck erfüllt, mit den Anforderungen unserer Anwendung übereinstimmt und die entsprechenden Funktionen überprüft werden.

### Discovery Process

| Portfolio Task | Proof |
|---|---|
| Plan discovery activities | **09.11.:** Auseinandersetzung mit den Problemen unserer Zielgruppen und Ausarbeitung eines gemeinsamen Lösungsansatzes anhand der Discovery-Dokumentation. |
| Maintain discovery evidence | **09.11.:** Zusammenstellung und Ergänzung von Quellen zu den Problemen von Studierenden und Unternehmen. Dokumentation der verwendeten Quellen und Einbindung der Mindmap in die Discovery-Unterlagen. |
| Identify discovery gaps | **09.11.:** Überprüfung der beschriebenen Nutzerprobleme und der daraus abgeleiteten Lösung. Diskussion darüber, weshalb sowohl Studierende als auch Unternehmen bei der Entwicklung berücksichtigt werden müssen. <br> **19.11.:** Untersuchung der Herausforderungen bei der Zuordnung externer Stellenangebote zu den vorgegebenen Tätigkeitsbereichen. |

### API

| Portfolio Task | Proof |
|---|---|
| Define the API purpose | **19.11.:** Entscheidung zur Einbindung externer Stellenangebote und zur Verwendung vorgegebener Tätigkeitsbereiche. <br> **06.–07.12.:** Konkretisierung der externen Datenanbindung über die Arbeitnow-API zur Ergänzung der von Unternehmen erstellten Praktikumsanzeigen (`137b616`). |
| Integrate API behavior | **06.–07.12.:** Implementierung der Arbeitnow-API-Anbindung und Integration der externen Stellenangebote in die bestehende Praktikumssuche (`137b616`). |
| Verify API readiness | **06.–07.12.:** Test verschiedener externer APIs. Einige Schnittstellen lieferten keine oder zu wenige geeignete Praktikumsanzeigen. Bei der Überprüfung der Arbeitnow-API zeigte sich außerdem, dass die Beschränkung auf Berlin zu wenige Ergebnisse lieferte. Daraufhin wurde der Suchbereich auf Deutschland erweitert. Zusätzlich wurde ein fehlendes Importmodul ergänzt (`b6623a1`). <br><br> **13.12.:** Erneute Überprüfung der Importfilter. Bei 4.515 verarbeiteten Anzeigen wurden zunächst nur zwei geeignete Praktikumsstellen gefunden. Daraufhin wurde die Beschränkung auf ausdrücklich erkannte Pflichtpraktika aufgehoben. Ein erneuter Import ergab 28 geeignete Anzeigen. Bei der anschließenden Überprüfung wurden fälschlicherweise übernommene Werkstudentenstellen festgestellt und eine zusätzliche Prüfung des Stellentitels ergänzt. Der abschließende Import verarbeitete 4.513 Anzeigen, von denen 25 die festgelegten Kriterien erfüllten. |
---

## Design Decisions that I led

- [01: Vorgegebene Tätigkeitsbereiche](../design-decisions/dd-01.md)
- [08: Umgang mit fehlenden Angaben bei der Praktikumsfilterung](../design-decisions/dd-08.md)
- [07: Einheitliches Datenmodell für Praktikumsanzeigen](../design-decisions/dd-07.md)
- [09: Auswahl geeigneter externer APIs](../design-decisions/dd-09.md)
- [10: Abruf und Speicherung externer Praktikumsanzeigen](../design-decisions/dd-10.md)

---

## AI Directory

| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
|---|---|---|---|---|
| 01 | ChatGPT | Erklärung von Git-Befehlen und Versionsverwaltung | - | Erklärung von Git-Befehlen, Branches, Commits und Merge-Konflikten. Die Befehle wurden eigenständig ausgeführt. Prompt sinngemäß: „Wie kann ich meine Änderungen auf einen separaten Branch pushen und wie können meine Teammitglieder diese Änderungen übernehmen?“ |
| 02 | ChatGPT | Verständnis der Praktikumssuche und Filterlogik | `app.py`, `templates/praktika.html` | Erklärung von GET-Parametern, Filterbedingungen und der Verarbeitung von Formulareingaben. Prompt sinngemäß: „Wie funktioniert die Filterung von Praktikumsanzeigen über GET-Parameter in Flask und wie bleiben ausgewählte Filter erhalten?“ |
| 03 | ChatGPT | Verständnis der Anbindung externer Stellenangebote | Arbeitnow-API-Integration | Erklärung grundlegender Konzepte zur Verarbeitung externer API-Daten und zum Umgang mit fehlenden Angaben. Prompt sinngemäß: „Wie werden Daten aus einer externen API verarbeitet und wie kann man mit fehlenden Angaben umgehen, ohne falsche Werte anzuzeigen?“ |
| 04 | ChatGPT | Zuordnung von Git-Commits zu dokumentierten Tätigkeiten | `docs/contributors/Maja-Pahlke.md` | Unterstützung bei der Zuordnung selbst bereitgestellter Commit-Hashes zu den implementierten Funktionen. Prompt sinngemäß: „Ordne meine Git-Commits den jeweiligen Tätigkeiten in meiner Activities-and-Proof-Tabelle zu.“ |
| 05 | ChatGPT | Unterstützung bei der Formulierung und Überarbeitung der Projektdokumentation | `docs/contributors/Maja-Pahlke.md`, `docs/design-decisions/` | Unterstützung bei der sprachlichen Strukturierung und Formulierung selbst erarbeiteter Inhalte, insbesondere der API-Tests und technischen Entscheidungen. Prompt sinngemäß: „Überprüfe meine Projektdokumentation auf fehlende Informationen und Wiederholungen und formuliere passende Ergänzungen.“ |
| 06 | ChatGPT | Unterstützung bei der Untersuchung externer APIs | API-Anbindung, docs/design-decisions/dd-09.md | Diskussion der Unterschiede zwischen externen Stellenanzeigen-APIs und der Kriterien für ihre Auswahl. Prompt sinngemäß: „Welche Unterschiede bestehen zwischen verschiedenen Jobsuche-APIs und worauf sollte bei ihrer Auswahl geachtet werden?“ |
| 07 | ChatGPT | Verständnis von Flask-Projektstrukturen | app.py, models.py, db.py | Erklärung der Aufgaben verschiedener Python-Dateien und der Zusammenarbeit zwischen Flask-Anwendung, Datenmodellen und Datenbank. Prompt sinngemäß: „Welche Aufgaben übernimmt models.py und wie funktioniert die Datenbankanbindung in Flask?“ |
| 08 | ChatGPT | Verständnis von Benutzerrollen und Zugriffsbeschränkungen | app.py, Navigation | Erklärung der Unterscheidung zwischen Studierenden, Unternehmen und nicht angemeldeten Besuchern sowie der rollenabhängigen Zugriffskontrolle. Prompt sinngemäß: „Wie funktioniert die rollenabhängige Navigation in Flask und wie wird der Zugriff auf bestimmte Funktionen eingeschränkt?“ |
| 09 | ChatGPT | Allgemeine Fehlersuche bei API-Importen | `imports/arbeitnow.py` | Erklärung möglicher Fehlerursachen und systematischer Testverfahren. Prompt sinngemäß: „Welche allgemeinen Ursachen kann es haben, wenn ein API-Import Daten abruft, aber keine passenden Ergebnisse findet? Erkläre mir, wie ich den Fehler eigenständig untersuchen kann.“ |
| 10 | ChatGPT | Verständnis von Datenformaten | API-Anbindung | Erklärung verschiedener Datenformate. Prompt sinngemäß: „Was ist JSON und wie wird es in Webanwendungen verwendet?“ |
