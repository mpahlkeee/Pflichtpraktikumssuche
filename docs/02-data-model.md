[← Documentation Home](README.md)

# Data Model

## Overview

Unsere Plattform basiert auf einer relationalen SQLite-Datenbank, auf die mithilfe von Flask-SQLAlchemy zugegriffen wird. Das Datenmodell umfasst sieben Tabellen für Benutzerkonten, Unternehmensprofile, Praktikumsanzeigen, Tätigkeitsbereiche, Kategoriezuordnungen sowie interne und externe Favoriten.

Die beiden Nutzergruppen – Studierende und Unternehmen – werden über eine gemeinsame Benutzerentität mit unterschiedlichen Rollen abgebildet. Unternehmensspezifische Informationen werden zusätzlich in einem separaten Unternehmensprofil gespeichert. Dadurch können Unternehmen eigene Praktikumsanzeigen veröffentlichen und verwalten, während Studierende die Plattform zur Suche und Verwaltung interessanter Praktikumsangebote nutzen können.

Die Plattform kombiniert direkt von Unternehmen veröffentlichte Praktikumsanzeigen mit externen Stellenangeboten, die über die Arbeitnow-API bezogen werden. Während direkt veröffentlichte Anzeigen dauerhaft in der relationalen Datenbank gespeichert werden, werden externe Anzeigen separat in einem JSON-Zwischenspeicher gespeichert und für die gemeinsame Darstellung aufbereitet.


## Entity-Relationship Diagram

```mermaid
erDiagram
    users ||..o| companies : besitzt
    users ||--o{ favorites : speichert
    users ||--o{ external_favorites : speichert
    companies ||..o{ internships : veroeffentlicht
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
        string title
        string description
        string requirements
        string location
        enum work_model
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

    external_favorites {
        int user_id PK,FK
        string external_id PK
        string title
        string company_name
        string application_url
    }
```

## External Data Integration

Neben den direkt veröffentlichten Praktikumsanzeigen werden externe Stellenangebote über die Arbeitnow-API bezogen.

Die externen Daten werden importiert, auf relevante Praktikumsangebote überprüft und separat zwischengespeichert. Dadurch muss nicht bei jedem Aufruf der Praktikumsübersicht eine erneute Anfrage an die externe API gesendet werden.

Für die Darstellung innerhalb der Plattform werden die externen Anzeigen an eine gemeinsame Anzeigestruktur angepasst und mit den direkt veröffentlichten Praktikumsanzeigen zusammengeführt.

Da externe Stellenanzeigen nicht zwangsläufig alle Informationen enthalten, kann der Umfang der verfügbaren Angaben von direkt veröffentlichten Anzeigen abweichen.

Die externe Datenquelle stellt eine Ergänzung zum relationalen Datenmodell dar und ist deshalb nicht als eigenständige Entität im Entity-Relationship Diagram enthalten.


## Entities and Relationships

### Users and Companies

Die Tabelle `users` bildet die gemeinsame Grundlage für beide Nutzergruppen. Über das Attribut `role` wird zwischen Studierenden (`student`) und Unternehmen (`company`) unterschieden.

Unternehmensspezifische Informationen werden getrennt von den allgemeinen Zugangsdaten in der Tabelle `companies` gespeichert. Bei der Registrierung eines Unternehmens wird automatisch ein entsprechendes Unternehmensprofil angelegt. Studierende benötigen hingegen kein zusätzliches Profil.

Zwischen den Tabellen `users` und `companies` besteht eine optionale One-to-One-Beziehung. Ein Benutzerkonto kann höchstens einem Unternehmensprofil zugeordnet sein, während jedes Unternehmensprofil genau einem Benutzerkonto zugeordnet sein muss.

Unternehmen können ihr öffentliches Unternehmensprofil bearbeiten sowie eigene Praktikumsanzeigen erstellen, bearbeiten und löschen. Die Berechtigungen werden anhand der jeweiligen Benutzerrolle und der Eigentumsverhältnisse innerhalb der Anwendungslogik überprüft.

Die Praktikumsübersicht, Such- und Filterfunktionen sowie die Detailansichten verfügbarer Anzeigen sind auch ohne Benutzerkonto zugänglich. Für die Nutzung der persönlichen Favoritenverwaltung ist hingegen eine Registrierung und Anmeldung als Studierender erforderlich.

### Internships

Die Tabelle `internships` dient ausschließlich der Speicherung von Praktikumsanzeigen, die direkt von registrierten Unternehmen veröffentlicht werden.

Zwischen den Tabellen `companies` und `internships` besteht eine One-to-Many-Beziehung. Ein Unternehmen kann mehrere Praktikumsanzeigen veröffentlichen, während jede direkt veröffentlichte Praktikumsanzeige genau einem Unternehmen zugeordnet sein muss.

Die über die Arbeitnow-API bezogenen Anzeigen werden separat zwischengespeichert und nicht dauerhaft in der Tabelle `internships` abgelegt. Für die gemeinsame Darstellung werden interne und externe Anzeigen innerhalb der Anwendungslogik zusammengeführt und an eine einheitliche Struktur angepasst.

Das Attribut `location` ermöglicht die Angabe unterschiedlicher Praktikumsstandorte. Bei direkt veröffentlichten Anzeigen erfolgt die Standortangabe über ein Freitextfeld, während die Standorte externer Anzeigen während des Imports überprüft werden.

Die Praktikumsdauer interner Anzeigen wird über das Attribut `duration_months` ausschließlich in Monaten gespeichert. Abweichende Dauerangaben externer Anzeigen, beispielsweise Zeitspannen in Wochen, werden weiterhin im JSON-Zwischenspeicher abgebildet. Für die gemeinsame Filterung werden Monatsangaben innerhalb der Anwendungslogik näherungsweise in Wochen umgerechnet.

Datenbank-Constraints gewährleisten die Einhaltung grundlegender Regeln, beispielsweise bei Angaben zur Praktikumsdauer und Vergütung. Ergänzende Validierungen werden innerhalb der Anwendungslogik und über die Eingabeformulare umgesetzt.

Über das Attribut `application_url` werden Links zum jeweiligen externen Bewerbungsprozess hinterlegt. Die eigentliche Bewerbung wird nicht innerhalb der Plattform durchgeführt, sondern erfolgt über die angegebene externe Bewerbungsseite.

### Categories

Die Tabelle `categories` enthält 22 vordefinierte wirtschaftswissenschaftlich ausgerichtete Tätigkeitsbereiche. Diese werden zentral in `values.py` definiert und beim Start der Anwendung in der Datenbank angelegt, sofern sie dort noch nicht vorhanden sind.

Über die Zuordnungstabelle `internship_categories` können interne Praktikumsanzeigen einem oder mehreren Tätigkeitsbereichen zugeordnet werden. Zwischen Praktikumsanzeigen und Tätigkeitsbereichen besteht somit eine Many-to-Many-Beziehung.

Bei direkt veröffentlichten Anzeigen wird über das Eingabeformular genau ein Tätigkeitsbereich ausgewählt. Das Datenmodell ermöglicht darüber hinaus grundsätzlich die Zuordnung mehrerer Kategorien zu einer Praktikumsanzeige.

Externe Praktikumsanzeigen werden während des Imports anhand definierter Suchbegriffe automatisch einem oder mehreren Tätigkeitsbereichen zugeordnet. Diese Zuordnungen werden separat im JSON-Zwischenspeicher gespeichert.

Die vordefinierten Kategorien schaffen eine einheitliche Grundlage für die Klassifizierung und Filterung der verfügbaren Praktikumsangebote.

Der zusammengesetzte Primärschlüssel der Zuordnungstabelle verhindert doppelte Kategoriezuordnungen. Beim Löschen einer internen Praktikumsanzeige oder einer Kategorie werden die zugehörigen Kategoriezuordnungen ebenfalls entfernt.

### Favorites

Die Tabelle `favorites` bildet die Verbindung zwischen Studierenden und den von ihnen gespeicherten internen Praktikumsanzeigen ab. Interessante Stellenangebote können einem Benutzerkonto zugeordnet und für einen späteren Zugriff gespeichert werden.

Zwischen Benutzern und internen Praktikumsanzeigen besteht eine Many-to-Many-Beziehung. Ein Benutzer kann mehrere Praktikumsanzeigen als Favoriten speichern, während eine Anzeige gleichzeitig von mehreren Benutzern favorisiert werden kann.

Der zusammengesetzte Primärschlüssel aus `user_id` und `internship_id` verhindert, dass dieselbe Praktikumsanzeige von einem Benutzer mehrfach als Favorit gespeichert wird.

Beim Löschen einer internen Praktikumsanzeige oder eines Benutzerkontos werden die entsprechenden Favoriteneinträge ebenfalls entfernt.


### External Favorites

Da externe Praktikumsanzeigen nicht dauerhaft in der Tabelle `internships` gespeichert werden, erfolgt deren Favoritenverwaltung über die separate Tabelle `external_favorites`.

Neben der Benutzer-ID (`user_id`) und der externen Anzeigen-ID (`external_id`) werden der Titel der Praktikumsanzeige, der Unternehmensname und der Bewerbungslink gespeichert.

Zwischen den Tabellen `users` und `external_favorites` besteht eine One-to-Many-Beziehung. Ein Benutzer kann mehrere externe Praktikumsanzeigen als Favoriten speichern.

Der zusammengesetzte Primärschlüssel aus `user_id` und `external_id` verhindert, dass dieselbe externe Praktikumsanzeige von einem Benutzer mehrfach als Favorit gespeichert wird.

Die externe Anzeigen-ID entspricht dem Slug der jeweiligen Arbeitnow-Anzeige. Da externe Anzeigen nicht in einer relationalen Tabelle gespeichert werden, besteht für dieses Attribut keine Fremdschlüsselbeziehung zu einer Praktikumsanzeige.


### Automatic Cleanup of External Favorites

Nach einem vollständigen und erfolgreichen Arbeitnow-Import werden die gespeicherten externen Favoriten mit dem neu importierten Anzeigenbestand abgeglichen.

Favoriten, deren externe Anzeigen-ID nicht mehr im aktuellen Anzeigenbestand enthalten ist, werden automatisch aus der Tabelle `external_favorites` entfernt.

Die Löschung erfolgt innerhalb einer Datenbanktransaktion. Anschließend wird der JSON-Zwischenspeicher ersetzt und die Datenbanktransaktion abgeschlossen.

Fehlgeschlagene, unvollständige, ungültige oder leere Importe führen nicht zur Bereinigung externer Favoriten. Schlägt eine Löschabfrage oder die Speicherung des Zwischenspeichers fehl, werden die vorgenommenen Datenbankänderungen zurückgerollt.

Die Bereinigung betrifft ausschließlich externe Favoriten. Interne Praktikumsanzeigen und interne Favoriten bleiben unverändert.

Das Fehlen einer Anzeige im aktuellen importierten Bestand bedeutet nicht zwangsläufig, dass die Anzeige auf der externen Plattform gelöscht wurde. Auch Änderungen an den Anzeigeninformationen können dazu führen, dass eine Anzeige die Importkriterien nicht mehr erfüllt.

## Related Design Decisions

- [01: Vorgegebene Tätigkeitsbereiche](design-decisions/dd-01.md)
- [06: Mehrstufige Datenvalidierung](design-decisions/dd-06.md)
- [07: Öffentliche Unternehmensprofile](design-decisions/dd-07.md)
- [08: Umgang mit fehlenden Angaben bei der Praktikumsfilterung](design-decisions/dd-08.md)
- [10: Abruf und Speicherung externer Praktikumsanzeigen](design-decisions/dd-10.md)
- [13: Rollenbasierte Benutzerverwaltung](design-decisions/dd-13.md)
