[← Documentation Home](README.md)

# Data Model

## Overview

Unsere Plattform basiert auf einer relationalen SQLite-Datenbank, auf die mithilfe von Flask-SQLAlchemy zugegriffen wird. Das Datenmodell umfasst Benutzerkonten, Unternehmensprofile, Praktikumsanzeigen, Tätigkeitsbereiche, Kategoriezuordnungen und Favoriten.

Die beiden Nutzergruppen – Studierende und Unternehmen – werden über eine gemeinsame Benutzerentität mit unterschiedlichen Rollen abgebildet. Unternehmensspezifische Informationen werden zusätzlich in einem separaten Unternehmensprofil gespeichert. Dadurch können Unternehmen eigene Praktikumsanzeigen veröffentlichen und verwalten, während Studierende die Plattform zur Suche und Verwaltung interessanter Praktikumsangebote nutzen können.

Die Plattform kombiniert direkt von Unternehmen veröffentlichte Praktikumsanzeigen mit externen Stellenangeboten, die über die Arbeitnow-API bezogen werden. Während direkt veröffentlichte Anzeigen dauerhaft in der relationalen Datenbank gespeichert werden, werden externe Anzeigen separat zwischengespeichert und für die gemeinsame Darstellung aufbereitet.

Der geografische Fokus der Plattform erstreckt sich auf ganz Deutschland. Die ursprüngliche Beschränkung auf Berlin wurde aufgehoben, um Studierenden eine größere Auswahl an geeigneten Praktikumsstellen zu bieten.

Für die Kategorisierung und Filterung der Praktikumsanzeigen stehen vordefinierte Tätigkeitsbereiche zur Verfügung. Ergänzend ermöglicht eine Suchfunktion das gezielte Auffinden relevanter Stellenangebote. Angemeldete Studierende können interessante Praktikumsanzeigen außerdem über eine persönliche Favoritenverwaltung speichern und zu einem späteren Zeitpunkt erneut aufrufen.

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

Unternehmensspezifische Informationen werden getrennt von den allgemeinen Zugangsdaten in der Tabelle `companies` gespeichert. Bei der Registrierung eines Unternehmens wird automatisch ein entsprechendes Unternehmensprofil angelegt. Studierende benötigen hingegen kein zusätzliches Profil.

Unternehmen können ihr öffentliches Unternehmensprofil bearbeiten sowie eigene Praktikumsanzeigen erstellen, bearbeiten und löschen. Die Berechtigungen werden anhand der jeweiligen Benutzerrolle und der Eigentumsverhältnisse innerhalb der Anwendungslogik überprüft.

Die Praktikumsübersicht, Such- und Filterfunktionen sowie die Detailansichten sind auch ohne Benutzerkonto zugänglich. Für die Nutzung der persönlichen Favoritenverwaltung ist hingegen eine Registrierung und Anmeldung erforderlich.

### Internships

Die Tabelle `internships` bildet das zentrale Datenmodell für Praktikumsanzeigen. Sie dient insbesondere der Speicherung von Stellenangeboten, die direkt von Unternehmen veröffentlicht werden.

Über das Attribut `source` kann zwischen unterschiedlichen Anzeigenquellen unterschieden werden. Direkt veröffentlichte Anzeigen werden der Quelle `direct` zugeordnet.

Direkt veröffentlichte Praktikumsanzeigen müssen einem registrierten Unternehmen zugeordnet sein. Das Datenmodell unterstützt darüber hinaus die Möglichkeit, externe Anzeigen anhand einer externen ID zu identifizieren, ohne dass zwingend ein Unternehmensprofil hinterlegt sein muss.

Die aktuell über die Arbeitnow-API bezogenen Anzeigen werden jedoch separat zwischengespeichert und nicht dauerhaft in der Tabelle `internships` abgelegt. Für die gemeinsame Darstellung werden interne und externe Anzeigen innerhalb der Anwendungslogik zusammengeführt und an eine einheitliche Struktur angepasst.

Das Attribut `location` ermöglicht die Angabe unterschiedlicher Praktikumsstandorte innerhalb Deutschlands. Damit können Praktikumsangebote unabhängig von ihrem jeweiligen Bundesland erfasst und dargestellt werden.

Datenbank-Constraints gewährleisten die Einhaltung grundlegender Regeln, beispielsweise bei Angaben zur Praktikumsdauer und Vergütung. Ergänzende Validierungen werden innerhalb der Anwendungslogik und über die Eingabeformulare umgesetzt.

Über das Attribut `application_url` werden Links zum jeweiligen externen Bewerbungsprozess hinterlegt. Die eigentliche Bewerbung wird nicht innerhalb der Plattform durchgeführt, sondern erfolgt über die angegebene externe Bewerbungsseite.


### Categories and Internship Categories

Die Tabelle `categories` enthält 22 vordefinierte wirtschaftswissenschaftlich ausgerichtete Tätigkeitsbereiche. Diese werden zentral in `values.py` definiert und beim Start der Anwendung in der Datenbank angelegt, sofern sie dort noch nicht vorhanden sind.

Über die Zuordnungstabelle `internship_categories` können Praktikumsanzeigen einem oder mehreren Tätigkeitsbereichen zugeordnet werden. Dadurch lassen sich auch Stellenangebote abbilden, die mehrere fachliche Schwerpunkte umfassen.

Bei direkt veröffentlichten Anzeigen wird über die Anwendungslogik ein Tätigkeitsbereich ausgewählt. Das Datenmodell ermöglicht darüber hinaus grundsätzlich die Zuordnung mehrerer Kategorien zu einer Praktikumsanzeige.

Die vordefinierten Kategorien schaffen eine einheitliche Grundlage für die Klassifizierung und Filterung der verfügbaren Praktikumsangebote.

Der zusammengesetzte Primärschlüssel der Zuordnungstabelle verhindert doppelte Kategoriezuordnungen. Beim Löschen einer Praktikumsanzeige werden die zugehörigen Kategoriezuordnungen ebenfalls entfernt.


### Favorites

Die Tabelle `favorites` bildet die Verbindung zwischen Studierenden und den von ihnen gespeicherten Praktikumsanzeigen ab. Interessante Stellenangebote können einem Benutzerkonto zugeordnet und für einen späteren Zugriff gespeichert werden.

Zwischen Benutzern und Praktikumsanzeigen besteht eine Many-to-Many-Beziehung. Ein Benutzer kann mehrere Praktikumsanzeigen als Favoriten speichern, während eine Anzeige gleichzeitig von mehreren Benutzern favorisiert werden kann.

Der zusammengesetzte Primärschlüssel verhindert, dass dieselbe Praktikumsanzeige von einem Benutzer mehrfach als Favorit gespeichert wird.

Beim Löschen einer Praktikumsanzeige oder eines Benutzerkontos werden die entsprechenden Favoriteneinträge ebenfalls entfernt.

Über die persönliche Favoritenübersicht können angemeldete Studierende ihre gespeicherten Praktikumsanzeigen erneut aufrufen und bei Bedarf aus ihrer Favoritenliste entfernen.

## External Data Integration

Neben den direkt veröffentlichten Praktikumsanzeigen werden externe Stellenangebote über die Arbeitnow-API bezogen.

Die externen Daten werden importiert, auf relevante Praktikumsangebote überprüft und separat zwischengespeichert. Dadurch muss nicht bei jedem Aufruf der Praktikumsübersicht eine erneute Anfrage an die externe API gesendet werden.

Für die Darstellung innerhalb der Plattform werden die externen Anzeigen an eine gemeinsame Anzeigestruktur angepasst und mit den direkt veröffentlichten Praktikumsanzeigen zusammengeführt.

Da externe Stellenanzeigen nicht zwangsläufig alle Informationen enthalten, kann der Umfang der verfügbaren Angaben von direkt veröffentlichten Anzeigen abweichen.

Die externe Datenquelle stellt eine Ergänzung zum relationalen Datenmodell dar und ist deshalb nicht als eigenständige Entität im Entity-Relationship Diagram enthalten.


## Related Design Decisions

- [01: Vorgegebene Tätigkeitsbereiche](design-decisions/dd-01.md)
- [06: Mehrstufige Datenvalidierung](design-decisions/dd-06.md)
- [07: Öffentliche Unternehmensprofile](design-decisions/dd-07.md)
- [08: Umgang mit fehlenden Angaben bei der Praktikumsfilterung](design-decisions/dd-08.md)
- [10: Abruf und Speicherung externer Praktikumsanzeigen](design-decisions/dd-10.md)
- [13: Rollenbasierte Benutzerverwaltung](design-decisions/dd-13.md)
