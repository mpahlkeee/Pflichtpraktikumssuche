"""Importiert Arbeitnow-Anzeigen und bereinigt externe Favoriten."""

import json
import re
import sqlite3
import sys
import time
from contextlib import closing
from datetime import date, datetime, timezone
from email.utils import parsedate_to_datetime
from html import unescape
from http.client import HTTPException
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import urlopen

from values import (
    API_SUCHBEGRIFFE, UNGENAUE_STANDORTE, CompensationStatus, WorkModel,
    standort_anzeige, standort_schluessel,
)

# API und Dateipfade
API_URL = "https://www.arbeitnow.com/api/job-board-api"

PROJEKTORDNER = Path(__file__).resolve().parents[1]
ZWISCHENSTAND = PROJEKTORDNER / ".tmp" / "arbeitnow.json"
DATENBANK = PROJEKTORDNER / "database.db"


# Allgemeine Erkennung von Praktika
PRAKTIKUM = re.compile(
    r"\b(?:(?:pflicht)?praktik(?:um|a|ant\w*)|intern(?:ship)?s?)\b",
    re.I,
)
# Werkstudentenstellen erkennen
WERKSTUDENT = re.compile(
    r"\b(?:werkstudent\w*|working[\s-]+student\w*|studentische[\s-]+hilfskraft)\b",
    re.I,
)

# Deutsche und englische Bezeichnungen für Pflichtpraktika
PFLICHT_BEGRIFFE = [
    r"pflicht[- ]?praktik(?:um|a|ant\w*)",
    r"(?:mandatory|compulsory)(?:\s*/\s*voluntary)?\s+internship",
    r"internship\s+(?:is\s+)?required\s+by\s+(?:(?:your|the)\s+)?"
    r"(?:university|degree (?:programme|program))",
]

PFLICHT = r"\b(?:" + "|".join(PFLICHT_BEGRIFFE) + r")\b"
PFLICHTPRAKTIKUM = re.compile(PFLICHT, re.I)


# Formulierungen, die Pflichtpraktika ausschließen
NEGATION_MUSTER = [
    rf"\b(?:kein\w*|no)\s+(?:ein\s+|a\s+)?{PFLICHT}",
    rf"{PFLICHT}\s*\?\s*nein\b",
    rf"{PFLICHT}\s+(?:sind\s+|ist\s+|is\s+|are\s+)?"
    r"(?:ausgeschlossen|unzulässig|nicht\s+(?:möglich|angeboten)"
    r"|not\s+(?:possible|offered|accepted))",
    r"\b(?:cannot|can['’]t|don['’]t|doesn['’]t|won['’]t|do not|does not)"
    rf"\s+(?:offer|accept|support)\s+(?:a\s+)?{PFLICHT}",
]

NEGATION = re.compile("|".join(NEGATION_MUSTER), re.I)


# Anzeigen, die ausschließlich freiwillige Praktika anbieten
NUR_FREIWILLIG_MUSTER = [
    r"(?:nur|ausschließlich)\s+(?:ein\s+)?freiwillige\w*\s+praktik\w*",
    r"freiwillige\w*\s+praktik\w*\s+(?:sind\s+)?"
    r"(?:nur|ausschließlich)\s+möglich",
    r"voluntary\s+intern(?:ship)?s?\s+only",
    r"only\s+(?:(?:offer|accept)\s+)?voluntary\s+intern(?:ship)?s?",
]

NUR_FREIWILLIG = re.compile(
    r"\b(?:" + "|".join(NUR_FREIWILLIG_MUSTER) + r")\b",
    re.I,
)


# Anzeigen, die ausschließlich Pflichtpraktika anbieten
PFLICHT_EXKLUSIV = re.compile(
    rf"\b(?:nur|ausschließlich|exclusively)\s+(?:als\s+)?{PFLICHT}",
    re.I,
)


# Formulierungen, die ein Pflichtpraktikum bestätigen
PFLICHT_BESTAETIGT_MUSTER = [
    rf"\b(?:this (?:position|internship) is|internship type:)"
    rf"\s+(?:a\s+)?{PFLICHT}",

    rf"\b(?:für ein (?:sechsmonatiges )?|need to complete (?:a\s+)?){PFLICHT}",

    rf"\b(?:wir bieten ein|we offer a)\s+{PFLICHT}",

    rf"\b(?:suche nach einem|suchst ein)\s+"
    rf"(?:sechsmonatiges\s+)?{PFLICHT}\s+(?:für|in Vollzeit)",

    rf"\b(?:für|als)\s+(?:ein\s+)?{PFLICHT}\s+(?:besetzen|an)",

    rf"\b{PFLICHT}\s+(?:is required|ist Voraussetzung)",
]

PFLICHT_BESTAETIGT = re.compile(
    "|".join(PFLICHT_BESTAETIGT_MUSTER),
    re.I,
)


# Formulierungen, bei denen ein Pflichtpraktikum möglich ist
PFLICHT_MOEGLICH_MUSTER = [
    rf"\b(?:bieten|bietet|offer|offers|accept|accepts)"
    rf"\b[^.;!?]{{0,45}}{PFLICHT}",

    rf"\b(?:suchst ein(?: vorgeschriebenes)?|looking for a"
    rf"|studierende im rahmen eines)\s+{PFLICHT}",

    rf"\bbei(?: einem)?\s+{PFLICHT}\s+können die aufgaben\b",

    rf"\b{PFLICHT}[^.;!?]{{0,55}}\b"
    r"(?:möglich|possible|accepted|preferred)\b",

    rf"\b(?:gehalt|vergütung|salary)\s*:[^;!?]{{0,65}}{PFLICHT}",

    rf"\b(?:type|art)\s*:\s*(?:unvergütetes\s+)?{PFLICHT}",
]

PFLICHT_MOEGLICH = re.compile(
    "|".join(PFLICHT_MOEGLICH_MUSTER),
    re.I,
)


# Hinweise auf ein vorgeschriebenes Praktikum im Studium
STUDIENPFLICHT_AM_SATZANFANG = re.compile(
    r"^(?:(?:this|an?) )?internship (?:is )?required by",
    re.I,
)


# Hinweise auf freiwillige Praktika als Alternative
FREIWILLIG_ALTERNATIVE = re.compile(
    r"\bfreiwillige[sn]? (?:orientierungs)?praktik(?:um|a)\b"
    r"|\bvoluntary (?:orientation )?internship\b",
    re.I,
)


# Prüfung des Formats von Ortsnamen
ORTSNAME = re.compile(
    r"[^\W\d_]+(?:[ .()'’\-–]+[^\W\d_]+)*\)?"
)


# Bekannte deutsche Städte für Anzeigen ohne Länderangabe
DEUTSCHE_STAEDTE = {
    "aachen", "augsburg", "berlin", "besigheim", "bielefeld",
    "bochum", "bonn", "braunschweig", "bremen", "chemnitz",
    "cologne", "darmstadt", "dortmund", "dresden", "duisburg",
    "düsseldorf", "erfurt", "essen", "frankfurt am main",
    "freiburg im breisgau", "fürth", "hamburg", "hanover",
    "hannover", "heidelberg", "karlsruhe", "kassel", "kiel",
    "koblenz", "köln", "leipzig", "lübeck", "magdeburg",
    "mainz", "mannheim", "mönchengladbach", "münchen",
    "munich", "nürnberg", "nuremberg", "offenbach am main",
    "osnabrück", "paderborn", "potsdam", "regensburg",
    "rostock", "saarbrücken", "schwerin", "stuttgart",
    "trier", "ulm", "wiesbaden", "wolfsburg", "wuppertal",
    "würzburg","gräfelfing",
}


# Mögliche Länderangaben für Deutschland
LAENDERKENNUNG = {"de", "deutschland", "germany"}


# Bundesländer sind keine konkreten Städte
BUNDESLAENDER = {
    "bayern", "bavaria", "baden-württemberg", "brandenburg",
    "hessen", "mecklenburg-vorpommern", "niedersachsen",
    "lower saxony", "nordrhein-westfalen",
    "north rhine-westphalia", "rheinland-pfalz",
    "rhineland-palatinate", "saarland", "sachsen", "saxony",
    "sachsen-anhalt", "schleswig-holstein", "thüringen",
    "thuringia",
}

KEINE_STADT = UNGENAUE_STANDORTE | LAENDERKENNUNG | BUNDESLAENDER


# Suchmuster für die vorgegebenen Tätigkeitsbereiche
KATEGORIEMUSTER = {}

for slug, begriffe in API_SUCHBEGRIFFE.items():
    suchbegriffe = [re.escape(begriff) for begriff in begriffe]
    muster = r"(?<!\w)(?:" + "|".join(suchbegriffe) + r")(?!\w)"
    KATEGORIEMUSTER[slug] = re.compile(muster, re.I)


def wartezeit_bei_drosselung(fehler):
    retry_after = fehler.headers.get("Retry-After", "").strip()
    if retry_after.isascii() and retry_after.isdigit():
        return max(1, int(retry_after))
    if retry_after:
        try:
            datum = parsedate_to_datetime(retry_after)
            if datum.tzinfo is None:
                datum = datum.replace(tzinfo=timezone.utc)
            return max(1, (datum - datetime.now(timezone.utc)).total_seconds())
        except (ValueError, OverflowError):
            pass
    return 60


def seite_lesen(url):
    for versuch in range(2):
        try:
            with urlopen(url, timeout=25) as antwort:
                return json.load(antwort)
        except HTTPError as fehler:
            if fehler.code != 429 or versuch == 1:
                raise

            wartezeit = wartezeit_bei_drosselung(fehler)
            if wartezeit > 60:
                raise
            fehler.close()
            print(f"HTTP 429. Erneuter Abruf in {wartezeit:.0f} Sekunden.", file=sys.stderr)
            time.sleep(wartezeit)


def angebot_pruefen(angebot):
    if not isinstance(angebot, dict):
        raise ValueError("Arbeitnow hat ein ungültiges Angebot geliefert.")

    for feld in ("slug", "title", "company_name", "location", "url"):
        if not isinstance(angebot.get(feld), str):
            raise ValueError(f"Arbeitnow hat ein ungültiges Pflichtfeld geliefert: {feld}")
    if not angebot["slug"].strip() or not isinstance(angebot.get("remote"), bool):
        raise ValueError("Arbeitnow hat eine ungültige ID oder Remote-Angabe geliefert.")

    beschreibung = angebot.get("description")
    if beschreibung is not None and not isinstance(beschreibung, str):
        raise ValueError("Arbeitnow hat eine ungültige Angebotsbeschreibung geliefert.")
    for feld in ("tags", "job_types"):
        werte = angebot.get(feld)
        if werte is None:
            continue
        if not isinstance(werte, list) or not all(isinstance(wert, str) for wert in werte):
            raise ValueError(f"Arbeitnow hat ein ungültiges Angebotsfeld geliefert: {feld}")


def angebote_abrufen():
    url = API_URL
    besuchte_seiten = set()
    bekannte_ids = set()
    endpunkt = urlsplit(API_URL)
    while url:
        seite = urlsplit(url)
        if (
            url in besuchte_seiten
            or (seite.scheme, seite.netloc, seite.path)
            != (endpunkt.scheme, endpunkt.netloc, endpunkt.path)
        ):
            raise ValueError(f"Unerwarteter Arbeitnow-Paginierungslink: {url}")

        besuchte_seiten.add(url)
        antwort = seite_lesen(url)
        if not isinstance(antwort, dict):
            raise ValueError("Arbeitnow hat eine ungültige API-Antwort geliefert.")
        angebote = antwort.get("data")
        links = antwort.get("links")
        if not isinstance(angebote, list) or not angebote:
            raise ValueError("Arbeitnow hat eine ungültige oder leere Angebotsseite geliefert.")
        if not isinstance(links, dict) or "next" not in links:
            raise ValueError("Arbeitnow hat keine Angabe zur nächsten Seite geliefert.")
        naechste_seite = links["next"]
        if naechste_seite is not None and (
            not isinstance(naechste_seite, str) or not naechste_seite.strip()
        ):
            raise ValueError("Arbeitnow hat einen ungültigen Paginierungslink geliefert.")

        if len(besuchte_seiten) == 1:
            print("Verbindung zur Arbeitnow-API hergestellt.", flush=True)
        for angebot in angebote:
            angebot_pruefen(angebot)
            slug = angebot["slug"].strip()
            if slug not in bekannte_ids:
                bekannte_ids.add(slug)
                yield angebot
        url = naechste_seite
        if url:
            time.sleep(3)


def beschreibung_als_text(beschreibung):
    text = re.sub(
        r"</?(?:p|li|div|h[1-6]|br|tr|td|dt|dd)\b[^>]*>", "\n",
        unescape(beschreibung), flags=re.I,
    )
    return re.sub(r"<[^>]*>", "", text)


def praktikum_pruefen(angebot, text=None):
    titel = angebot.get("title") or ""
    tags = angebot.get("tags") or []
    stellenarten = angebot.get("job_types") or []

    # Werkstudentenstellen ausschließen
    if WERKSTUDENT.search(titel):
        return "keine_praktika"

    merkmale = " ".join([titel] + tags + stellenarten)
    pflicht_im_titel = bool(PFLICHTPRAKTIKUM.search(titel))

    if not PRAKTIKUM.search(merkmale) and not pflicht_im_titel:
        return "keine_praktika"

    if text is None:
        text = beschreibung_als_text(angebot.get("description") or "")
    saetze = re.split(r"[!\n]+|\.(?=\s|$)", text)
    gesamttext = f"{titel}\n{text}"
    if NUR_FREIWILLIG.search(gesamttext):
        return "unklare_praktika"

    pflicht_exklusiv = False
    pflicht_bestaetigt = pflicht_im_titel
    pflicht_moeglich = pflicht_im_titel
    for satz in [titel] + saetze:
        if not PFLICHTPRAKTIKUM.search(satz):
            continue
        # Eine Ablehnung hat Vorrang vor positiven Hinweisen aus anderen Sätzen.
        if NEGATION.search(satz):
            return "unklare_praktika"
        if PFLICHT_EXKLUSIV.search(satz):
            pflicht_exklusiv = True
        if PFLICHT_BESTAETIGT.search(satz):
            pflicht_bestaetigt = True
            pflicht_moeglich = True
        if STUDIENPFLICHT_AM_SATZANFANG.search(satz.strip()):
            pflicht_bestaetigt = True
        if PFLICHT_MOEGLICH.search(satz):
            pflicht_moeglich = True

    if pflicht_exklusiv:
        return "pflichtpraktika"
    if pflicht_bestaetigt and not FREIWILLIG_ALTERNATIVE.search(gesamttext):
        return "pflichtpraktika"
    if pflicht_moeglich:
        return "pflichtpraktikum_moeglich"
    return "unklare_praktika"


def deutscher_standort(angebot):
    teile = [" ".join(teil.split()) for teil in (angebot.get("location") or "").split(",")]
    stadt = teile[0]
    schluessel = standort_schluessel(stadt)

    if schluessel in KEINE_STADT or not ORTSNAME.fullmatch(stadt):
        return None

    if len(teile) == 1 and schluessel in DEUTSCHE_STAEDTE:
        return standort_anzeige(stadt)

    if len(teile) == 2 and standort_schluessel(teile[1]) in LAENDERKENNUNG:
        # Mehrfachstandorte und reine Arbeitsmodellangaben sind keine Stadt.
        if not re.search(r"\b(?:oder|or|und|and|remote|office|homeoffice|hybrid)\b", stadt, re.I):
            return standort_anzeige(stadt)

    return None

    teile = [" ".join(teil.split()) for teil in (angebot.get("location") or "").split(",")]
    stadt = teile[0]
    schluessel = standort_schluessel(stadt)
    if schluessel in KEINE_STADT or not ORTSNAME.fullmatch(stadt):
        return None
    if len(teile) == 1 and schluessel in DEUTSCHE_STAEDTE:
        return standort_anzeige(stadt)
    if len(teile) == 2 and standort_schluessel(teile[1]) in LAENDERKENNUNG:
        # Mehrfachstandorte und reine Arbeitsmodellangaben sind keine Stadt.
        if not re.search(r"\b(?:oder|or|und|and|remote|office|homeoffice|hybrid)\b", stadt, re.I):
            return standort_anzeige(stadt)
    return None


def filterdaten_lesen(text, pflichtstatus):
    daten = {}
    arbeitsmodelle = {
        "hybrid": WorkModel.HYBRID,
        "vor ort": WorkModel.ONSITE,
        "on-site": WorkModel.ONSITE,
        "onsite": WorkModel.ONSITE,
        "remote": WorkModel.REMOTE,
    }
    tage_pro_woche = r"(?:[ \t]+\(\d+\s+(?:tage|days)\s*/\s*(?:woche|week)\))?"
    modellnamen = "|".join(arbeitsmodelle)
    modellangaben = re.findall(
        r"^\s*(?:arbeitsmodus|arbeitsmodell|work model)\s*:\s*"
        rf"({modellnamen}){tage_pro_woche}[ \t]*\.?[ \t]*$",
        text, re.I | re.M,
    )
    modelle = set()
    for angabe in modellangaben:
        modelle.add(arbeitsmodelle[angabe.casefold()])
    if len(modelle) == 1:
        daten["work_model"] = modelle.pop()

    unbezahlt = re.search(rf"\b(?:unvergütetes|unbezahltes|unpaid)\s+{PFLICHT}", text, re.I)
    if pflichtstatus == "pflichtpraktika":
        unbezahlt = unbezahlt or re.search(
            r"\b(?:the internship is unpaid|das praktikum ist unbezahlt)\b", text, re.I
        )
    bezahlt = re.search(
        rf"(?im)^[ \t]*(?:gehalt|vergütung|salary)\s*:\s*[1-9][\d.,]*\s*€"
        rf"(?:\s*/\s*(?:monat|month))?\s*\(\s*{PFLICHT}\s*\)", text,
    )
    if bezahlt and not unbezahlt:
        daten["compensation_status"] = CompensationStatus.PAID
    elif unbezahlt and not bezahlt:
        daten["compensation_status"] = CompensationStatus.UNPAID

    # Allgemeine Dauerangaben sind bei Angeboten mit zwei Praktikumsarten mehrdeutig.
    monate = set(re.findall(
        rf"\b{PFLICHT}\s+(?:für\s+|\(dauer\s*:\s*)(\d+)\s+monate\b", text, re.I,
    ))
    monate.update(re.findall(
        rf"\b{PFLICHT}\s+im rahmen deines studiums\s*\(dauer\s*:\s*(\d+)\s+monate\b",
        text, re.I,
    ))
    if re.search(rf"\bsechsmonatige\w*\s+{PFLICHT}", text, re.I):
        monate.add("6")
    monate.update(re.findall(rf"\bnur\s+{PFLICHT}\s*·\s*(\d+)\s+monate\b", text, re.I))
    dauer_label = "tätigkeitsdauer"
    if not FREIWILLIG_ALTERNATIVE.search(text):
        dauer_label = "tätigkeitsdauer|dauer|duration"
    if not monate:
        monate.update(re.findall(
            rf"^[ \t]*(?:{dauer_label})\s*:\s*(\d+)\s+(?:monate|months)[ \t]*\.?[ \t]*$",
            text, re.I | re.M,
        ))
    if len(monate) == 1:
        daten["duration_months"] = int(monate.pop())
    elif not monate:
        wochen = set(re.findall(
            rf"^[ \t]*(?:{dauer_label})\s*:\s*(\d+)(?:\s*[-–]\s*(\d+))?\s+"
            r"(?:wochen|weeks)[ \t]*\.?[ \t]*$", text, re.I | re.M,
        ))
        if len(wochen) == 1:
            minimum, maximum = wochen.pop()
            daten["duration_min_weeks"] = int(minimum)
            daten["duration_max_weeks"] = int(maximum or minimum)

    startangaben = set(re.findall(
        r"^[ \t]*(?:startdatum|beginn|start date)\s*:\s*"
        r"(\d{4}-\d{2}-\d{2}|\d{1,2}\.\d{1,2}\.\d{4})[ \t]*$",
        text, re.I | re.M,
    ))
    if len(startangaben) == 1:
        datum = startangaben.pop()
        datumsformat = "%Y-%m-%d"
        if "." in datum:
            datumsformat = "%d.%m.%Y"
        try:
            daten["start_date"] = datetime.strptime(datum, datumsformat).date()
        except ValueError:
            pass
    return daten


def angebot_aufbereiten(angebot):
    text = beschreibung_als_text(angebot.get("description") or "")
    pflichtstatus = praktikum_pruefen(angebot, text)
    if pflichtstatus == "keine_praktika":
        return None
    standort = deutscher_standort(angebot)
    if not standort:
        return None

    titel = angebot["title"].strip()
    tags = angebot.get("tags") or []
    kontext = " ".join([titel] + tags)
    kategorien = []
    for kategorie, muster in KATEGORIEMUSTER.items():
        if muster.search(kontext):
            kategorien.append(kategorie)

    unternehmen = (angebot.get("company_name") or "").strip()
    if not titel or not unternehmen or not kategorien:
        return None

    url = angebot.get("url") or ""
    try:
        link = urlsplit(url)
    except ValueError:
        return None
    if link.scheme != "https" or link.netloc != "www.arbeitnow.com":
        return None
    if not link.path.startswith("/jobs/") or not link.path.removeprefix("/jobs/").strip("/"):
        return None

    anzeige = {
        "source": "arbeitnow",
        "external_id": angebot["slug"].strip(),
        "title": titel,
        "company_name": unternehmen,
        "location": standort,
        "category_slugs": kategorien,
        "application_url": url,
        "pflichtstatus": pflichtstatus,
    }
    anzeige.update(filterdaten_lesen(text, pflichtstatus))
    return anzeige


def zwischenstand_abrufen():
    """Liest die Ergebnisse des letzten vollständigen Imports."""
    try:
        with ZWISCHENSTAND.open(encoding="utf-8") as datei:
            anzeigen = json.load(datei)
        if not isinstance(anzeigen, list):
            raise ValueError("Der Zwischenstand muss eine Liste enthalten.")
        for anzeige in anzeigen:
            if not isinstance(anzeige, dict):
                raise ValueError("Der Zwischenstand enthält eine ungültige Anzeige.")
            if "start_date" in anzeige:
                anzeige["start_date"] = date.fromisoformat(anzeige["start_date"])
        return anzeigen
    except FileNotFoundError:
        return None
    except (OSError, ValueError, TypeError) as fehler:
        print(f"Arbeitnow-Zwischenstand konnte nicht gelesen werden: {fehler}", file=sys.stderr)
        return None


def zwischenstand_speichern(anzeigen):
    ZWISCHENSTAND.parent.mkdir(exist_ok=True)
    # Flask soll auch während des Schreibens einen vollständigen Stand lesen.
    datei = NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=ZWISCHENSTAND.parent,
        suffix=".tmp", delete=False,
    )
    temp_pfad = Path(datei.name)
    try:
        with datei:
            json.dump(anzeigen, datei, ensure_ascii=False, default=str)
        temp_pfad.replace(ZWISCHENSTAND)
    finally:
        temp_pfad.unlink(missing_ok=True)


def import_veroeffentlichen(anzeigen):
    if not anzeigen:
        raise ValueError("Der Arbeitnow-Import enthält keine geeigneten Anzeigen.")

    # Der erste Import kann vor der Initialisierung der Flask-Datenbank erfolgen.
    if not DATENBANK.is_file():
        zwischenstand_speichern(anzeigen)
        return

    aktuelle_ids = {anzeige["external_id"] for anzeige in anzeigen}
    datenbank_uri = f"{DATENBANK.resolve().as_uri()}?mode=rw"
    with closing(sqlite3.connect(datenbank_uri, uri=True)) as verbindung, verbindung:
        # Parallele Importe sollen Cache und Favoriten in derselben Reihenfolge aktualisieren.
        verbindung.execute("BEGIN IMMEDIATE")
        tabelle = verbindung.execute(
            "SELECT 1 FROM sqlite_schema WHERE type = 'table' AND name = 'external_favorites'"
        ).fetchone()
        if tabelle is not None:
            favoriten = verbindung.execute(
                "SELECT user_id, external_id FROM external_favorites"
            ).fetchall()
            for user_id, external_id in favoriten:
                if external_id not in aktuelle_ids:
                    verbindung.execute(
                        "DELETE FROM external_favorites WHERE user_id = ? AND external_id = ?",
                        (user_id, external_id),
                    )

        # Scheitert das Speichern, nimmt SQLite die Löschungen zurück.
        zwischenstand_speichern(anzeigen)


def main():
    print("Arbeitnow-Import gestartet.", flush=True)
    anzeigen_nach_pfad = {}
    anzahl = 0
    try:
        for angebot in angebote_abrufen():
            anzahl += 1
            if anzahl % 1000 == 0:
                print(f"{anzahl} Anzeigen verarbeitet.", flush=True)
            anzeige = angebot_aufbereiten(angebot)
            if anzeige:
                pfad = urlsplit(anzeige["application_url"]).path.rstrip("/")
                if pfad not in anzeigen_nach_pfad:
                    anzeigen_nach_pfad[pfad] = anzeige
        anzeigen = list(anzeigen_nach_pfad.values())
        import_veroeffentlichen(anzeigen)
    except (OSError, HTTPException, ValueError, sqlite3.Error) as fehler:
        print(f"Arbeitnow-Import fehlgeschlagen: {fehler}", file=sys.stderr, flush=True)
        if isinstance(fehler, HTTPError):
            if fehler.code == 429:
                print(
                    f"Erneuter Import frühestens in {wartezeit_bei_drosselung(fehler):.0f} Sekunden.",
                    file=sys.stderr, flush=True,
                )
            fehler.close()
        return 1

    print(f"Arbeitnow-Import abgeschlossen: {anzahl} Anzeigen verarbeitet, "
          f"{len(anzeigen)} geeignete Anzeigen.", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
