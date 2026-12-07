[← Product Discovery](README.md)

# Tests

### Test 01 – Benutzerfreundlichkeit von Login und Registrierung

**Ausgangssituation:**  
Ursprünglich war die Login-Funktion in die Registrierungsseite integriert.

**Testergebnis:**  
Beim Ausprobieren der Anwendung wurde festgestellt, dass der Zugang zur Login-Funktion nicht intuitiv genug war. Bereits registrierte Nutzer mussten zunächst die Registrierungsseite aufrufen, um sich anmelden zu können.

**Anpassung:**  
Login und Registrierung wurden voneinander getrennt und als eigenständige Buttons nebeneinander in der Navigationsleiste platziert.

**Ziel der Anpassung:**  
- Intuitivere Navigation
- Schnellere Erreichbarkeit der Login-Funktion
- Klare Unterscheidung zwischen Anmeldung und Registrierung
- Verbesserung der Benutzerfreundlichkeit

## Raw Material

**Vorher:**

![Login – Before](material/04-te/Login%20Before.png)

**Nachher:**

![Login – After](material/04-te/Login%20After.png)


## Test 02 – Vergleich verschiedener Job-APIs

### Ausgangssituation:
Ursprünglich war geplant, mehrere externe Job-APIs in unsere Plattform einzubinden, um möglichst viele passende Pflichtpraktikumsangebote bereitzustellen.

Dafür wurden verschiedene kostenlose Schnittstellen untersucht, darunter Jooble, Adzuna, die Bundesagentur für Arbeit und Arbeitnow.

### Testergebnis:
Beim Ausprobieren der verschiedenen APIs wurde festgestellt, dass einige Schnittstellen nur wenige oder keine für unsere Pflichtpraktikumssuche geeigneten Ergebnisse lieferten.

Die Arbeitnow-API lieferte im Vergleich dazu besser nutzbare Ergebnisse und ließ sich ohne größeren technischen Aufwand einbinden.

### Anpassung:
Wir haben uns entschieden, zunächst ausschließlich die Arbeitnow-API zu verwenden.

Auf die Integration weiterer Schnittstellen wurde aufgrund der geringen Anzahl geeigneter Ergebnisse und des begrenzten Projektumfangs verzichtet.

Die Möglichkeit, zukünftig weitere APIs einzubinden, bleibt bestehen.

### Getestete APIs:
- Jooble
- Adzuna
- Bundesagentur für Arbeit
- Arbeitnow

---

## Test 03 – Erweiterung des Suchgebiets von Berlin auf Deutschland

### Ausgangssituation:
Ursprünglich war unsere Pflichtpraktikumssuche ausschließlich auf Berlin ausgerichtet.

Dementsprechend sollten auch die über externe APIs eingebundenen Stellenangebote auf Berlin begrenzt werden.

### Testergebnis:
Beim Testen der externen Stellensuche wurde festgestellt, dass die Beschränkung auf Berlin nur wenige geeignete Praktikumsangebote lieferte.

Dadurch wäre die Auswahl für Studierende sehr eingeschränkt gewesen.

Eine Erweiterung des Suchgebiets auf ganz Deutschland ermöglichte es, mehr potenziell geeignete Stellenangebote zu berücksichtigen.

### Anpassung:
Wir haben uns entschieden, die externe Praktikumssuche nicht ausschließlich auf Berlin zu beschränken, sondern Stellenangebote aus ganz Deutschland einzubeziehen.

Dadurch können Studierende auch Praktikumsmöglichkeiten außerhalb Berlins finden.

### Ziel der Anpassung:

- Größere Auswahl an Praktikumsangeboten
- Vermeidung einer zu starken Einschränkung der Suchergebnisse
- Berücksichtigung von Praktikumsmöglichkeiten außerhalb Berlins
- Verbesserung des Nutzens der externen API-Anbindung

