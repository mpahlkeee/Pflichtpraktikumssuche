[← Documentation Home](README.md)


# Data Model

## Overview

Unsere Plattform verwendet eine relationale SQLite-Datenbank, auf die über Flask-SQLAlchemy zugegriffen wird. Das Datenmodell umfasst Benutzerkonten, Unternehmensprofile, Praktikumsanzeigen, Tätigkeitsbereiche, Kategoriezuordnungen und Favoriten.

Die beiden Nutzergruppen, Studierende und Unternehmen, werden über eine gemeinsame Benutzerentität mit unterschiedlichen Rollen abgebildet. Unternehmen besitzen zusätzlich ein Unternehmensprofil, über das sie eigene Praktikumsanzeigen veröffentlichen und verwalten können.

Das Datenmodell ermöglicht die einheitliche Speicherung direkt veröffentlichter und zukünftig über externe APIs bezogener Praktikumsanzeigen. Alle Anzeigen beziehen sich ausschließlich auf den Standort Berlin.

Vordefinierte Tätigkeitsbereiche bilden die Grundlage für die Kategorisierung und Filterung der Praktikumsanzeigen. Über die Favoritenverwaltung sollen Studierende interessante Praktikumsanzeigen speichern und später erneut aufrufen können.

## Entity-Relationship Diagram

```mermaid
erDiagram
    users ||..o| companies : besitzt
    users ||--o{ favorites : speichert
    companies o|..o{ internships : veroeffentlicht
    internships ||--o{ favorites : wird_favorisiert
    internships ||--o{ internship_categories : besitzt
    categories ||--o{ internship_categories : wird_zugeordnet

    users {
        int id PK
        string email UK
        string password_hash
        enum role
    }

    companies {
        int id PK
        int user_id FK,UK
        string name
        string description
        string website_url
    }

    internships {
        int id PK
        int company_id FK
        enum source
        string external_id
        string title
        string description
        string requirements
        string location
        enum work_model
        int duration_min_weeks
        int duration_max_weeks
        int duration_months
        enum compensation_status
        decimal compensation_amount
        date start_date
        string application_url
    }

    categories {
        int id PK
        string slug UK
        string name
    }

    internship_categories {
        int internship_id PK,FK
        int category_id PK,FK
    }

    favorites {
        int user_id PK,FK
        int internship_id PK,FK
    }
```

## Entities and Relationships

### Users and Companies

Die Tabelle `users` bildet die gemeinsame Grundlage für beide Nutzergruppen. Über das Attribut `role` wird zwischen Studierenden (`student`) und Unternehmen (`company`) unterschieden.

Unternehmensspezifische Informationen werden getrennt von den allgemeinen Zugangsdaten in der Tabelle `companies` gespeichert. Bei der Registrierung eines Unternehmens wird automatisch ein zugehöriges Unternehmensprofil erstellt. Studierende benötigen hingegen kein zusätzliches Profil.

Unternehmen können ihr öffentliches Unternehmensprofil bearbeiten sowie eigene Praktikumsanzeigen erstellen, bearbeiten und löschen. Die Rollen- und Eigentümerprüfung erfolgt innerhalb der Anwendungslogik.

### Internships

Die Tabelle `internships` bildet das zentrale Angebot der Plattform ab. Sie ermöglicht die gemeinsame Speicherung eigener und externer Praktikumsanzeigen.

Über das Attribut `source` werden die Anzeigenquellen unterschieden:

- `direct`: Direkt von Unternehmen veröffentlichte Anzeigen
- `jooble`: Anzeigen von Jooble
- `adzuna`: Anzeigen von Adzuna
- `ba`: Anzeigen der Bundesagentur für Arbeit

Direkt veröffentlichte Praktikumsanzeigen müssen einem registrierten Unternehmen zugeordnet sein. Externe Anzeigen können hingegen unabhängig von einem Unternehmensprofil gespeichert werden und benötigen eine externe ID. Die Kombination aus Anzeigenquelle und externer ID verhindert doppelte Einträge innerhalb derselben externen Quelle.

Datenbank-Constraints stellen sicher, dass Praktikumsanzeigen ausschließlich den Standort Berlin aufweisen und die Angaben zur Praktikumsdauer und Vergütung konsistent sind.

Über `application_url` werden Links zum externen Bewerbungsprozess gespeichert. Bewerbungen selbst werden nicht innerhalb der Plattform verwaltet.

### Categories and Internship Categories

Die Tabelle `categories` enthält 22 vordefinierte wirtschaftswissenschaftlich ausgerichtete Tätigkeitsbereiche. Diese werden zentral in `values.py` definiert und beim Start der Anwendung in der Datenbank angelegt, sofern sie noch nicht vorhanden sind.

Über die Zuordnungstabelle `internship_categories` können Praktikumsanzeigen mehreren Tätigkeitsbereichen zugeordnet werden. Dadurch lassen sich auch fachübergreifende Praktikumsanzeigen abbilden.

Bei direkt veröffentlichten Anzeigen wird über die aktuelle Anwendungslogik jeweils ein Tätigkeitsbereich ausgewählt. Das Datenmodell unterstützt darüber hinaus die Zuordnung mehrerer Tätigkeitsbereiche.

Der zusammengesetzte Primärschlüssel verhindert doppelte Kategoriezuordnungen. Beim Löschen einer Praktikumsanzeige werden die zugehörigen Kategoriezuordnungen automatisch entfernt.

### Favorites

Die Tabelle `favorites` bildet die vorgesehene Interaktion zwischen Studierenden und dem Praktikumsangebot ab. Interessante Praktikumsanzeigen können dadurch einem Benutzerkonto zugeordnet und für einen späteren Zugriff gespeichert werden.

Der zusammengesetzte Primärschlüssel verhindert, dass dieselbe Praktikumsanzeige von einem Benutzer mehrfach als Favorit gespeichert wird. Beim Löschen einer Praktikumsanzeige oder eines Benutzerkontos werden die zugehörigen Favoriten automatisch entfernt.

## Related Design Decisions

[Link to the Design Decisions that explain important choices in your data model, such as the representation of user roles, relationships between entities, or data integrity constraints. Keep the rationale in those documents rather than duplicating it here. Use relative links for referencing, like so:

- [01: How to access the database - SQL or SQLAlchemy](design-decisions/dd-01.md)

[**Important:** The documented data model, including related Design Decisions, must reflect your app's actual implementation.]
