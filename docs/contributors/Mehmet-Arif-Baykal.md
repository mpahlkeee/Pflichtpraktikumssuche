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

## Favoritenfunktion

Ich war für die Implementierung der Favoritenfunktion verantwortlich. Das Feature ermöglicht es angemeldeten Studierenden, Praktikumsanzeigen zu speichern, zu einem späteren Zeitpunkt erneut aufzurufen und aus ihrer persönlichen Favoritenliste zu entfernen.

Die Favoritenfunktion unterstützt sowohl direkt von Unternehmen veröffentlichte Praktikumsanzeigen als auch externe Praktikumsanzeigen der Arbeitnow-API.

Die Implementierung umfasst sowohl das Backend mit Flask und die Speicherung der Favoriten mithilfe von SQLAlchemy als auch die Darstellung im Frontend mithilfe von Jinja2-Templates. Zusätzlich wurden entsprechende Schaltflächen in der Praktikumsübersicht und auf den Detailseiten sowie eine separate Favoritenübersicht implementiert.

Durch eine serverseitige Rollen- und Zugriffsprüfung wird sichergestellt, dass ausschließlich angemeldete Studierende die Favoritenfunktion nutzen und auf ihre eigenen gespeicherten Anzeigen zugreifen können.

### Speicherung lokaler und externer Favoriten

Die Speicherung der Favoriten unterscheidet sich abhängig von der Herkunft der Praktikumsanzeige.

Bei direkt veröffentlichten Anzeigen wird in der Tabelle `favorites` eine Verknüpfung zwischen dem Benutzerkonto und der bestehenden Praktikumsanzeige über `user_id` und `internship_id` hergestellt. Die eigentliche Praktikumsanzeige wird dabei nicht erneut gespeichert.

Da externe Praktikumsanzeigen nicht vollständig in der SQLite-Datenbank gespeichert werden, wurde für diese eine separate Tabelle `external_favorites` implementiert. In dieser werden neben der Benutzer-ID die externe Anzeigen-ID, der Titel, der Unternehmensname und der Bewerbungslink gespeichert.

Beim Aufrufen eines externen Favoriten wird zunächst geprüft, ob die Anzeige noch im aktuellen Arbeitnow-Import vorhanden ist. Ist dies der Fall, werden die verfügbaren Informationen aus dem JSON-Zwischenspeicher angezeigt.

Ist der Zwischenspeicher vorübergehend nicht verfügbar oder die Anzeige darin nicht auffindbar, kann für einen noch gespeicherten Favoriten eine reduzierte Detailansicht auf Grundlage der gespeicherten Informationen bereitgestellt werden.

### Automatische Bereinigung externer Favoriten

Bei einem vollständigen, erfolgreichen und nicht leeren Arbeitnow-Import werden die gespeicherten externen Favoriten mit dem neu importierten Anzeigenbestand abgeglichen.

Favoriten, deren externe Anzeigen-ID nicht mehr im aktuellen Anzeigenbestand enthalten ist, werden automatisch entfernt. Dadurch wird verhindert, dass veraltete Anzeigen dauerhaft in den persönlichen Favoritenlisten verbleiben.

Bei fehlgeschlagenen, unvollständigen oder leeren Importen bleiben die bisherigen Favoriten erhalten. Interne Favoriten sind von dieser Bereinigung nicht betroffen.

### Schritt-für-Schritt-Anleitung zur Überprüfung

1. Registrieren Sie sich als Studierende*r oder melden Sie sich mit einem bestehenden Studierendenkonto an.
2. Öffnen Sie die Praktikumsübersicht in der Anwendung.
3. Wählen Sie eine Praktikumsanzeige aus und klicken Sie auf das Herz-Symbol, um die Anzeige als Favorit zu speichern.
4. Öffnen Sie über die Navigationsleiste den Bereich „Favoriten“.
5. Überprüfen Sie, ob die gespeicherte Praktikumsanzeige in der persönlichen Favoritenübersicht angezeigt werden.
7. Öffnen Sie eine gespeicherte Praktikumsanzeige über die Favoritenübersicht, um erneut auf die Detailseite zu gelangen.
8. Entfernen Sie eine Anzeige aus den Favoriten und überprüfen Sie, ob diese nicht mehr in der Favoritenübersicht erscheint.
9. Melden Sie sich ab und rufen Sie die Favoritenübersicht über die URL `/favoriten` auf. Sie werden zur Anmeldung weitergeleitet.
10. Melden Sie sich mit einem Unternehmenskonto an und rufen Sie die URL `/favoriten` auf. Der Zugriff wird mit HTTP 403 verweigert.

### Eigentumsnachweise

| **Aktivitäten** | **Beweis, z. B. git Commits** | **Verwendete Quellen** |
|---|---|---|
| Implementierung einer dynamischen Flask-Route zum Abrufen eines Praktikums anhand seiner ID | [bc12452](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/bc12452) | HWR FS-WD Tutorial |
| Implementierung der Praktikumsdetailseite zur Darstellung aller gespeicherten Informationen einer Anzeige | [bc12452](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/bc12452) | HWR-FS-WD-Tutorial |
| Ergänzung von Links in der Praktikumsübersicht zur jeweiligen Detailseite | [bc12452](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/bc12452) | HWR-FS-WD-Tutorial |
| Implementierung einer Fehlerbehandlung für nicht vorhandene Praktika mit HTTP 404 | [bc12452](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/bc12452) | HWR-FS-WD-Tutorial |
| Erstellung einer verständlichen 404-Fehlerseite mit Rückweg zur Praktikumsübersicht | [bc12452](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/bc12452) | - |
| Implementierung der Speicherung lokaler Favoriten durch eine Verknüpfung zwischen Benutzerkonto und Praktikumsanzeige in der Tabelle `favorites` | [7c1ca64](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/7c1ca64) | HWR FS-WD Tutorial |
| Erweiterung des Datenmodells um die Tabelle `external_favorites` zur separaten Speicherung externer Favoriten | [7c1ca64](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/7c1ca64) | HWR-FS-WD-Tutorial |
| Implementierung der Speicherung ausgewählter Informationen externer Anzeigen, insbesondere Anzeigen-ID, Titel, Unternehmensname und Bewerbungslink | [7c1ca64](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/7c1ca64) | - |
| Implementierung der Flask-Routen zum Speichern und Entfernen lokaler und externer Favoriten | [7c1ca64](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/7c1ca64) | HWR-FS-WD-Tutorial |
| Implementierung einer persönlichen Favoritenübersicht zur gemeinsamen Darstellung lokaler und externer Favoriten | [7c1ca64](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/7c1ca64) | HWR-FS-WD-Tutorial |
| Integration der Favoriten-Schaltflächen in die Praktikumsübersicht und die Praktikumsdetailseiten | [7c1ca64](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/7c1ca64) | HWR-FS-WD-Tutorial|
| Implementierung einer serverseitigen Rollen- und Zugriffsprüfung zur Beschränkung der Favoritenfunktion auf angemeldete Studierende | [7c1ca64](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/7c1ca64) | HWR-FS-WD-Tutorial |
| Implementierung der Prüfung, ob eine gespeicherte externe Anzeige weiterhin im aktuellen Arbeitnow-Import vorhanden ist | [7c1ca64](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/7c1ca64) | - |
| Implementierung einer reduzierten Detailansicht für nicht mehr im aktuellen Arbeitnow-Import enthaltene Favoriten auf Grundlage der gespeicherten Informationen | [7c1ca64](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/7c1ca64) | - |



---
## Portfolio Ownership

Ich übernehme Portfolio **C** in unserem **4-Personen-Team**.

Meine Verantwortung umfasst die Koordination der User Experience sowie die Sicherstellung eines konsistenten Softwaredesigns und einer einheitlichen Codestruktur.

Dabei liegt der Fokus auf einem verständlichen Nutzerablauf, einer konsistenten Navigation, einer einheitlichen Benutzeroberfläche sowie der Integration der einzelnen Features in die bestehende Anwendung.

| Portfolio Task | Proof |
| --- | --- |
| **User Experience** | |
| Maintain the central user journey | *29.10.2026:* Mitwirkung an der Analyse der Zielgruppe und ihrer Probleme bei der Pflichtpraktikumssuche. [4bea526](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/4bea526) |
| | *02.11.2026:* Überarbeitung und Ergänzung der identifizierten Nutzerprobleme als Grundlage für die Gestaltung des Nutzerablaufs. [aeb4607](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/aeb4607), [fb68ccf](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/fb68ccf) |
| | *19.11.2026:* Gemeinsame Abstimmung des zentralen Nutzerablaufs von der Praktikumssuche über die Detailansicht bis zur externen Bewerbung. |
| | *30.11.2026:* Erweiterung des zentralen Nutzerablaufs durch die Implementierung der Praktikumsdetailseite. [bc12452](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/bc12452) |
| | *07.12.2026:* Dokumentation der Designentscheidung zum öffentlichen Zugriff auf die Praktikumsübersicht und die Praktikumsdetailseiten ohne vorherige Anmeldung. [3cb72ac](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/3cb72ac) |
| | *09.12.2026:* Erweiterung des Nutzerablaufs um die Möglichkeit, lokale und externe Praktikumsanzeigen als Favoriten zu speichern und erneut aufzurufen. [7c1ca64](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/7c1ca64) |
| Integrate navigation and page structure | *24.11.2026:* Abstimmung der Navigationsstruktur und der unterschiedlichen Navigationsmöglichkeiten für Studierende, Unternehmen und nicht angemeldete Nutzer*innen. |
| Integrate forms and feedback | *27.11.2026:* Abstimmung einer einheitlichen Darstellung von Formularen, Fehlermeldungen und Rückmeldungen unter Verwendung von Bootstrap. |
| | *30.11.2026:* Implementierung einer verständlichen 404-Fehlerseite für nicht vorhandene Praktikumsanzeigen. [bc12452](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/bc12452) |
| | *09.12.2026:* Integration der Formulare zum Speichern und Entfernen von Favoriten sowie visuelle Kennzeichnung gespeicherter Anzeigen durch Herz-Symbole. [7c1ca64](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/7c1ca64) |
| Maintain UI terminology | *19.11.2026:* Abstimmung der einheitlichen Verwendung des Produktnamens „Praktify“ sowie zentraler Begriffe wie „Praktika“, „Favoriten“, „Meine Anzeigen“ und „Unternehmensprofil“. |
| **Design + Code Coherence** | |
| Enforce software-design boundaries | *20.11.2026:* Abstimmung der grundlegenden Projektstruktur und der Trennung zwischen Flask-Routen, Geschäftslogik, Datenmodellen, Formularen und Templates. |
| | *30.11.2026:* Implementierung der Praktikumsdetailseite innerhalb der bestehenden Flask-Anwendungsstruktur unter Verwendung von Flask-Routing, Datenbankabfragen und Jinja2-Templates. [bc12452](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/bc12452) |
| | *07.12.2026:* Gemeinsame Besprechung der Einhaltung der technischen Kursvorgaben hinsichtlich der verwendeten Technologien und der bestehenden Softwarearchitektur.|
| Integrate cross-cutting code conventions | *24.11.2026:* Abstimmung einheitlicher Benennungskonventionen für Funktionen, Variablen und Flask-Routen sowie der Wiederverwendung bestehender Komponenten. |
| Monitor code integration | *19.11.2026:* Gemeinsame Abstimmung der Vorgehensweise zur Versionsverwaltung mit Git und GitHub, insbesondere zur Erstellung separater Feature-Branches, zur Nutzung von Pull Requests und zum Zusammenführen der Änderungen in den Main-Branch, um Merge-Konflikte zu vermeiden und eine konsistente Codebasis sicherzustellen. |*27.11.2026 :* Gemeinsame Abstimmung des Implementierungsfortschritts und der Abhängigkeiten zwischen den einzelnen Features der Teammitglieder. |
| | *09.12.2026:* Abschließende gemeinsame Überprüfung der Integration der einzelnen Features. |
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

