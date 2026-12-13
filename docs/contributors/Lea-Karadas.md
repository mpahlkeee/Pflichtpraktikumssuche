[← Contributors](README.md)

# Lea Karadas

## Meta-Goals

### Target grade
Ich strebe die Note 1,3 an, da ich damit sehr zufrieden wäre und weiß, dass der Kurs anspruchsvoll ist, da wir zum ersten mal Python benutzen.

### Personal goals
Meine persönlichen Ziele für dieses Modul sind, meine Programmierkenntnisse zu verbessern und zu lernen wie man vollständige Webanwendungen entwickelt. Ich möchte sowohl die Frontend- als auch die Backend-Entwicklung besser verstehen und praktische Erfahrungen mit Datenbanken und APIs sammeln. 

Ein weiteres Ziel ist es, Git und GitHub sicher zu nutzen, um meinen Code zu verwalten, Änderungen nachzuverfolgen und die Zusammenarbeit im Team zu erleichtern.

Außerdem möchte ich meine Problemlösungsfähigkeiten verbessern und lernen, effektiv im Team zusammenzuarbeiten.

## Eidesstattliche Erklärung

**[Lea Karadas, Matrikelnr.: 77202285794]**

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

### Registrierung und Login

Ich war für die Implementierung der Registrierung und des Login-Systems von Praktify verantwortlich. Dazu gehörten die Registrierung von Studierenden und Unternehmen, die Anmeldung und Abmeldung, die sichere Speicherung von Passwörtern, die Sessionverwaltung sowie die Verwaltung der Benutzerrollen und Zugriffsrechte.

Nutzer können sich mit ihrer E-Mail-Adresse und ihrem Passwort registrieren und dabei ihre Rolle (Studierende oder Unternehmen) auswählen. Nach erfolgreicher Registrierung werden sie automatisch angemeldet und zur Startseite weitergeleitet. Bereits registrierte Nutzer können sich mit ihren Zugangsdaten anmelden und bleiben während der Nutzung der Anwendung eingeloggt. Außerdem können sie sich wieder abmelden. Passwörter werden mithilfe eines Hash-Verfahrens sicher gespeichert. Bestimmte Funktionen sind abhängig von der jeweiligen Benutzerrolle zugänglich.

### Schritt-für-Schritt-Durchführung in der App

1. Praktify öffnen.
2. Zur Registrierungsseite navigieren.
3. Als Studierende oder Unternehmen registrieren.
4. Nach erfolgreicher Registrierung wird man automatisch angemeldet und zur Startseite weitergeleitet.
5. Mit einem bestehenden Account über die Login-Seite anmelden.
6. Über die Logout-Funktion abmelden.


### Suchfunktion für Praktikumsstellen

Ich war außerdem für die Implementierung der Suchfunktion in der Praktika-Übersicht von Praktify verantwortlich. Ziel der Funktion ist es, Studierenden die gezielte Suche nach passenden Praktikumsstellen zu ermöglichen.

Die Suchleiste wurde in die bestehende Praktika-Übersicht integriert und ermöglicht die Suche nach dem Titel der Praktikumsstelle, dem Unternehmen, dem Standort, der Beschreibung und der Kategorie. Dabei werden sowohl lokal gespeicherte Praktikumsangebote als auch externe Arbeitnow-Einträge berücksichtigt.

Die Suche unterstützt Teilbegriffe und ignoriert Groß- und Kleinschreibung. Außerdem können mehrere Suchbegriffe miteinander kombiniert werden, sodass die Ergebnisse weiter eingegrenzt werden. Die Suchanfrage wird über eine GET-Anfrage an die bestehende Flask-Route übergeben und serverseitig mithilfe von SQLAlchemy verarbeitet.

Die Suchfunktion wurde so umgesetzt, dass sie mit den bereits vorhandenen Filtern zusammenarbeitet. Bei einer leeren Suchanfrage werden weiterhin alle entsprechenden Praktikumsangebote angezeigt. Werden keine passenden Ergebnisse gefunden, erscheint eine entsprechende Hinweismeldung.

### Schritt-für-Schritt-Durchführung in der App

1. Praktify öffnen.
2. Zur Praktika-Übersichtsseite navigieren.
3. Einen Suchbegriff in die Suchleiste eingeben, beispielsweise eine Stellenbezeichnung, ein Unternehmen oder einen Standort.
4. Die Suche über den Suchbutton starten.
5. Die passenden Praktikumsangebote werden angezeigt.
6. Bei Bedarf die Suche mit den vorhandenen Filtern kombinieren.
7. Wenn keine passenden Ergebnisse vorhanden sind, wird eine entsprechende Meldung angezeigt.
 

## Nachweis der Eigenleistung

| Aktivitäten | Nachweis, z. B. Git-Commits | Verwendete Quellen |
| --- | --- | --- |
| Registrierung von Studierenden | [Commit 3b49796](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/3b49796) | Projekt-Tutorials und Flask-Dokumentation |
| Registrierung von Unternehmen | [Commit 3b49796](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/3b49796) | Projekt-Tutorials und Flask-Dokumentation |
| Validierung der Registrierungsdaten und Passworteingaben | [Commit 3b49796](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/3b49796) | HWR-Projekt-Tutorial: Flask und Formulare |
| Login und Authentifizierung | [Commit 3b49796](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/3b49796) | Projekt-Tutorials und Flask-Dokumentation |
| Sichere Passwortspeicherung | [Commit 3b49796](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/3b49796) | Projekt-Tutorials |
| Sessionverwaltung | [Commit 3b49796](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/3b49796) | Projekt-Tutorials und Flask-Dokumentation |
| Logout-Funktion | [Commit 3b49796](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/3b49796) | Projekt-Tutorials und Flask-Dokumentation |
| Benutzerrollen und Zugriffsrechte | [Commit 3b49796](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/3b49796) | Projekt-Tutorials |
| Login- und Registrierungsoberfläche | [Commit 3b49796](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/3b49796) | Projekt-Tutorials und HTML-Dokumentation | | [Commit 3b49796](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/3b49796) | Flask-Dokumentation |
| Rollenabhängige Navigation | [Commit e7332cc](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/e7332cc) | Projekt-Tutorials und bestehende Projektstruktur |
| Anpassung der Navigation für Unternehmen (Entfernung der Favoriten) | [Commit e7332cc](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/e7332cc) | Bestehende Projektstruktur und Benutzerrollen | 
| Implementierung der Suchleiste für Praktikumsstellen in der Praktika-Übersicht | [Commit 664f815 – Implement searchbar for Internships](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/664f815) | HWR-Projekt-Tutorial, HTML- und Flask-Dokumentation |
| Serverseitige Verarbeitung der Suchanfragen mit Flask und SQLAlchemy | [Commit 664f815](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/664f815) | HWR-Projekt-Tutorial, Flask- und SQLAlchemy-Dokumentation |
| Erweiterung der Suche auf lokale und externe Praktikumsangebote von Arbeitnow | [Commit 664f815](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/664f815) | Bestehende Projektstruktur, Arbeitnow-Daten |
| Kombination der Suchfunktion mit den vorhandenen Filtern sowie Anzeige einer Meldung bei keinen Treffern | [Commit 664f815](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/664f815) | Bestehende Projektstruktur |
| Erstellung und Gestaltung der Menüleiste mit Verlinkungen zu den wichtigsten Seiten | [Commit 6e3b113](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/6e3b113) | HWR-Projekt-Tutorial: HTML + CSS und User Interface |
---

# Portfolio B – Lea Karadas
## Portfolio Ownership
Ich übernehme Portfolio B in unserem 4-Personen-Team. Meine Verantwortung umfasst die Ausarbeitung und Weiterentwicklung des App Scopes sowie die Mitarbeit bei der Integration des Datenmodells. Dabei achte ich darauf, dass die Produktidee, die Zielgruppe und der Funktionsumfang von Praktify klar definiert sind. Außerdem arbeite ich gemeinsam mit meinen Teammitgliedern an der Abstimmung der Datenbankstruktur und überprüfe deren Übereinstimmung mit den Anforderungen und der tatsächlichen Implementierung.
## App Scope
| Portfolio Task | Proof |
|---|---|
| **Synthesize discovery findings** | **29.10.2026:** Überarbeitung des Lösungsvorschlags für Praktify, um den Zusammenhang zwischen dem Problem der Zielgruppe und der geplanten Lösung klarer darzustellen. [Commit: c2afde1](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/c2afde1) <br><br>  **29.10.2026:** Überarbeitung der Projektziele und Konkretisierung der grundlegenden Ausrichtung von Praktify. [Commit: 3071adf](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/3071adf) <br><br> **09.11.2026:** Überarbeitung der Design Challenge, um das Problem und die Herausforderungen der Zielgruppe genauer zu beschreiben. [Commit: e1d2d6f](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/e1d2d6f) |
| **Maintain the value proposition** | **02.11.2026:** Überarbeitung des Value Proposition Textes, um den Mehrwert von Praktify deutlicher herauszustellen und die Beschreibung an der Produktidee auszurichten. [Commit: ac32bed](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/ac32bed) |
| **Control project scope** | **29.10.2026:** Überarbeitung der README mit weiteren Projektinformationen, um die Ausrichtung und den geplanten Funktionsumfang von Praktify verständlicher darzustellen. [Commit: ce8c6cc](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/ce8c6cc) <br><br> **24.11.2026:** Mitarbeit an der Menüleiste und Navigation der Anwendung. [Commit: 6e3b113](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/6e3b113) <br><br> **25.11.2026:** Implementierung der Registrierung und Anmeldung mit rollenbasierter Benutzerverwaltung. [Commit: 3b49796](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/3b49796) <br><br> **27.11.2026:** Anpassung der Navigation, sodass Unternehmen keinen Zugriff auf den Menüpunkt „Favoriten“ haben. [Commit: e7332cc](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/e7332cc) <br><br> **29.11.2026:** Überarbeitung der Designentscheidung zur rollenbasierten Navigation. [Commit: 1c9889a](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/1c9889a) <br><br> **08.12.2026:** Implementierung einer Suchleiste für Praktikumsanzeigen. [Commit: 664f815](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/664f815) |
| **Maintain feedback response** |Während der Projektentwicklung wurden Rückmeldungen aus Teamgesprächen, Reviews und Tests aufgenommen und bewertet. Dabei wurde geprüft, welche Verbesserungsvorschläge sinnvoll und umsetzbar sind. <br><br> Beispielsweise wurde beim Testen festgestellt, dass der Zugang zum Login nicht intuitiv genug war. Daraufhin wurden Login und Registrierung als getrennte Buttons in der Navigationsleiste platziert. Außerdem wurde die Suche von Berlin auf ganz Deutschland erweitert, da die ursprüngliche Einschränkung zu wenigen passenden Praktikumsangeboten führte. <br><br>Zusätzlich wurden Rückmeldungen zur Bedienbarkeit und zur Navigation der Anwendung berücksichtigt. Dabei wurde beispielsweise darauf geachtet, dass Unternehmen nur die für sie relevanten Funktionen sehen und nicht benötigte Menüpunkte ausgeblendet werden.<br><br> In gemeinsamen Besprechungen wurde außerdem die Qualität der externen Praktikumsangebote thematisiert. Dabei wurde festgestellt, dass die Arbeitnow-API teilweise nicht genügend passende Praktikumsangebote liefert. Diese Einschränkung wurde bei der Bewertung der Suchfunktion berücksichtigt. Da die API dennoch eine sinnvolle Ergänzung zur eigenen Praktikumsdatenbank darstellt, wurde entschieden, sie weiterhin zu verwenden und die begrenzte Anzahl geeigneter Ergebnisse als Verbesserungspotenzial festzuhalten.|
## Data Integration
| Portfolio Task | Proof |
|---|---|
| **Integrate the data model** | **08.12.2026:** Gemeinsame Abstimmung des Datenmodells mit Leonie. Dabei wurden die benötigten Entitäten, Tabellen, Beziehungen und Kardinalitäten besprochen. Leonie hat die vereinbarten Änderungen anschließend implementiert. Ich habe mich an der Abstimmung beteiligt und die Dokumentation des Datenmodells überarbeitet. [Commit: e7a7b85](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/e7a7b85) |
| **Coordinate data constraints** |**8.12.2026** Überprüfung der SQLite-Datenbank mit DB Browser for SQLite. Dabei habe ich mir die vorhandenen Tabellen und deren Struktur angesehen, um die Datenbank im Hinblick auf die Anforderungen der Anwendung besser nachvollziehen und überprüfen zu können. |
| **Review schema changes** | **08.12.2026:** Überarbeitung der Datenmodelldokumentation mit genaueren Beschreibungen der Entitäten, Beziehungen, Kardinalitäten und Datenbankstrukturen. Zusätzlich wurden die externe Datenintegration über die Arbeitnow API und der geografische Umfang der Anwendung dokumentiert. [Commit: e7a7b85](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/e7a7b85) <br><br> **10.12.2026:** Weitere Überarbeitung der Dokumentation zur genaueren Darstellung der Praktikumsanzeigen und Favoriten sowie der zugehörigen Datenbankstrukturen. [Commit: 4660854](https://github.com/mpahlkeee/Pflichtpraktikumssuche/commit/4660854) |
| **Verify database readiness** | **11.12.2026** Abgleich der Datenmodelldokumentation mit der bestehenden SQLite-Datenbank. Dabei wurden die dokumentierten Tabellen und Beziehungen mit der tatsächlichen Implementierung verglichen, um mögliche Abweichungen festzustellen. |
---
## Design Decisions that I led

- [04: Externer Bewerbungsprozess](../design-decisions/dd-04.md)
- [05: Rollenabhängige Navigationsleiste für Unternehmen](../design-decisions/dd-05.md)
- [13: Rollenbasierte Nutzerverwaltung](../design-decisions/dd-13.md)
- [14: Gestaltung des Registrierungsprozesses](../design-decisions/dd-14.md)


---

## AI Directory

| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
|---|---|---|---|---|
| 01 | ChatGPT | Unterstützung beim Verständnis der Funktionsweise von Flask-Routen und der Umsetzung von Login und Registrierung | `app.py`, `forms.py` | ChatGPT wurde verwendet, um die Funktionsweise von Flask-Routen, GET- und POST-Anfragen sowie die Formularverarbeitung zu erklären. Der Code wurde selbstständig geschrieben und mithilfe der Erklärungen umgesetzt. Prompt: „Kannst du mir erklären, wie eine Login- und Registrierungsfunktion in Flask aufgebaut ist und welche Schritte bei einer Anmeldung durchgeführt werden?“ |
| 02 | ChatGPT | Unterstützung bei der Fehlersuche im Login- und Registrierungsprozess | `app.py`, `login.html`, `register.html` | Bei auftretenden Problemen wurden Fehlverhalten und Fehlermeldungen beschrieben, um mögliche Ursachen zu verstehen und Lösungsansätze zu erhalten. Die vorgeschlagenen Lösungen wurden selbst überprüft und umgesetzt. Prompt: „Nach der Registrierung werde ich direkt wieder zur Login-Seite weitergeleitet. Ich möchte stattdessen, dass der Nutzer automatisch angemeldet wird und auf die Startseite gelangt. Woran könnte das liegen?“ |
| 03 | ChatGPT | Unterstützung beim Verständnis der Benutzerrollen und rollenabhängigen Zugriffsrechte | `app.py`, `base.html` | ChatGPT wurde zur Erklärung der Unterscheidung zwischen Studierenden und Unternehmen sowie der rollenabhängigen Darstellung von Navigationselementen und Funktionen verwendet. Die Umsetzung erfolgte selbstständig. Prompt: „Wie kann ich in Flask zwischen Studierenden und Unternehmen unterscheiden und dafür sorgen, dass bestimmte Navigationselemente oder Funktionen nur für die jeweilige Benutzerrolle angezeigt werden?“ |
| 04 | ChatGPT | Unterstützung bei der Formulierung und Strukturierung der Projektdokumentation | `docs/design-decisions/README.md`, AI Directory | ChatGPT wurde zur sprachlichen Überarbeitung und Strukturierung der Beschreibung der eigenen Implementierung sowie zur Unterstützung bei der Dokumentation der Eigenleistung verwendet. Prompt: „Kannst du die Beschreibung meiner Implementierung von Login und Registrierung verständlicher und strukturierter formulieren, ohne die technischen Inhalte zu verändern?“ |
| 05 | ChatGPT | Unterstützung beim Verständnis von SQLAlchemy-Suchabfragen | `app.py` | ChatGPT wurde genutzt, um die Funktionsweise von SQLAlchemy-Abfragen mit mehreren Suchfeldern und der Methode `ilike()` besser zu verstehen. Prompt: „Wie kann ich mit SQLAlchemy eine Suche umsetzen, bei der ein Suchbegriff gleichzeitig in mehreren Spalten wie Titel, Unternehmen und Standort gesucht wird?“ |
| 06 | ChatGPT | Unterstützung bei der Verarbeitung mehrerer Suchbegriffe | `app.py` | ChatGPT wurde verwendet, um zu verstehen, wie mehrere Suchbegriffe getrennt und miteinander kombiniert werden können, damit die Suchergebnisse weiter eingegrenzt werden. Prompt: „Wie kann ich mehrere Wörter aus einem Suchfeld einzeln verarbeiten und dafür sorgen, dass alle Wörter in den Suchergebnissen berücksichtigt werden?“ |
