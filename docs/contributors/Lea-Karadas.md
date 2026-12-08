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
---
## Portfolio Ownership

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
