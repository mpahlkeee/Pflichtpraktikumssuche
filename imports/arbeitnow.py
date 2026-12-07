"""Liest und prüft Arbeitnow-Anzeigen ohne Datenbankzugriff."""

import json
import re
import sys
import time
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


API_URL = "https://www.arbeitnow.com/api/job-board-api"
ABRUFFEHLER = (OSError, HTTPException, ValueError, KeyError, TypeError, AttributeError)
ZWISCHENSTAND = Path(__file__).resolve().parents[1] / ".tmp" / "arbeitnow.json"

PRAKTIKUM = re.compile(
    r"\b(?:(?:pflicht)?praktik(?:um|a|ant\w*)|intern(?:ship)?s?)\b", re.I
)
PFLICHTPRAKTIKUM = re.compile(
    r"\b(?:pflicht[- ]?praktik(?:um|a|ant\w*)"
    r"|(?:mandatory|compulsory)(?:\s*/\s*voluntary)?\s+internship"
    r"|internship\s+(?:is\s+)?required\s+by\s+(?:(?:your|the)\s+)?"
    r"(?:university|degree (?:programme|program)))\b",
    re.I,
)
NEGATION = re.compile(
    rf"\b(?:kein\w*|no)\s+(?:ein\s+|a\s+)?{PFLICHTPRAKTIKUM.pattern}"
    rf"|{PFLICHTPRAKTIKUM.pattern}(?:\s*\?\s*nein\b"
    r"|\s+(?:sind\s+|ist\s+|is\s+|are\s+)?"
    r"(?:ausgeschlossen|unzulässig|nicht\s+(?:möglich|angeboten)|not\s+(?:possible|offered|accepted)))"
    r"|\b(?:cannot|can['’]t|don['’]t|doesn['’]t|won['’]t|do not|does not)"
    rf"\s+(?:offer|accept|support)\s+(?:a\s+)?{PFLICHTPRAKTIKUM.pattern}",
    re.I,
)
NUR_FREIWILLIG = re.compile(
    r"\b(?:(?:nur|ausschließlich)\s+(?:ein\s+)?freiwillige\w*\s+praktik\w*"
    r"|freiwillige\w*\s+praktik\w*\s+(?:sind\s+)?(?:nur|ausschließlich)\s+möglich"
    r"|voluntary\s+intern(?:ship)?s?\s+only"
    r"|only\s+(?:(?:offer|accept)\s+)?voluntary\s+intern(?:ship)?s?)\b",
    re.I,
)
PFLICHT = PFLICHTPRAKTIKUM.pattern
PFLICHT_EXKLUSIV = re.compile(
    rf"\b(?:nur|ausschließlich|exclusively)\s+(?:als\s+)?{PFLICHT}", re.I
)
PFLICHT_BESTAETIGT = re.compile(
    rf"(?:\b(?:this (?:position|internship) is|internship type:)\s+(?:a\s+)?{PFLICHT}"
    rf"|\b(?:für ein (?:sechsmonatiges )?|need to complete (?:a\s+)?){PFLICHT}"
    rf"|\b(?:wir bieten ein|we offer a)\s+{PFLICHT}"
    rf"|\b(?:suche nach einem|suchst ein)\s+(?:sechsmonatiges\s+)?{PFLICHT}\s+(?:für|in Vollzeit)"
    rf"|\b(?:für|als)\s+(?:ein\s+)?{PFLICHT}\s+(?:besetzen|an)"
    rf"|\b{PFLICHT}\s+(?:is required|ist Voraussetzung))",
    re.I,
)
PFLICHT_MOEGLICH = re.compile(
    rf"(?:\b(?:bieten|bietet|offer|offers|accept|accepts)\b[^.;!?]{{0,45}}{PFLICHT}"
    rf"|\b(?:suchst ein(?: vorgeschriebenes)?|looking for a|studierende im rahmen eines)\s+{PFLICHT}"
    rf"|\bbei(?: einem)?\s+{PFLICHT}\s+können die aufgaben\b"
    rf"|\b{PFLICHT}[^.;!?]{{0,55}}\b(?:möglich|possible|accepted|preferred)\b"
    rf"|\b(?:gehalt|vergütung|salary)\s*:[^;!?]{{0,65}}{PFLICHT}"
    rf"|\b(?:type|art)\s*:\s*(?:unvergütetes\s+)?{PFLICHT})",
    re.I,
)
FREIWILLIG_ALTERNATIVE = re.compile(
    r"\bfreiwillige[sn]? (?:orientierungs)?praktik(?:um|a)\b"
    r"|\bvoluntary (?:orientation )?internship\b", re.I
)

ORTSNAME = re.compile(r"[^\W\d_]+(?:[ .()'’\-–]+[^\W\d_]+)*\)?")
# Bei Freitext ohne Land nur eindeutig zuordenbare Ortsangaben auswerten.
DEUTSCHE_STAEDTE = frozenset({
    "aachen", "augsburg", "berlin", "besigheim", "bielefeld", "bochum",
    "bonn", "braunschweig", "bremen", "chemnitz", "cologne", "darmstadt",
    "dortmund", "dresden", "duisburg", "düsseldorf", "erfurt", "essen",
    "frankfurt am main", "freiburg im breisgau", "fürth", "hamburg", "hanover",
    "hannover", "heidelberg", "karlsruhe", "kassel", "kiel", "koblenz", "köln",
    "leipzig", "lübeck", "magdeburg", "mainz", "mannheim", "mönchengladbach",
    "münchen", "munich", "nürnberg", "nuremberg", "offenbach am main",
    "osnabrück", "paderborn", "potsdam", "regensburg", "rostock", "saarbrücken",
    "schwerin", "stuttgart", "trier", "ulm", "wiesbaden", "wolfsburg", "wuppertal",
    "würzburg",
})
LAENDERKENNUNG = {"de", "deutschland", "germany"}
KEINE_STADT = UNGENAUE_STANDORTE | LAENDERKENNUNG | {
    "bayern", "bavaria", "baden-württemberg", "brandenburg", "hessen",
    "mecklenburg-vorpommern", "niedersachsen", "lower saxony",
    "nordrhein-westfalen", "north rhine-westphalia", "rheinland-pfalz",
    "rhineland-palatinate", "saarland", "sachsen", "saxony", "sachsen-anhalt",
    "schleswig-holstein", "thüringen", "thuringia",
}
KATEGORIEMUSTER = {
    slug: re.compile(
        r"(?<!\w)(?:" + "|".join(re.escape(begriff) for begriff in begriffe) + r")(?!\w)",
        re.I,
    )
    for slug, begriffe in API_SUCHBEGRIFFE.items()
}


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
    try:
        with urlopen(url, timeout=25) as antwort:
            return json.load(antwort)
    except HTTPError as fehler:
        if fehler.code != 429:
            raise

        wartezeit = wartezeit_bei_drosselung(fehler)
        if wartezeit > 60:
            raise
        fehler.close()
        print(f"HTTP 429. Erneuter Abruf in {wartezeit:.0f} Sekunden.", file=sys.stderr)
        time.sleep(wartezeit)
        with urlopen(url, timeout=25) as antwort:
            return json.load(antwort)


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
        if len(besuchte_seiten) == 1:
            print("Verbindung zur Arbeitnow-API hergestellt.", flush=True)
        for angebot in antwort["data"]:
            slug = angebot.get("slug")
            if not isinstance(slug, str):
                continue
            slug = slug.strip()
            if slug and slug not in bekannte_ids:
                bekannte_ids.add(slug)
                yield angebot
        url = antwort["links"]["next"]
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
    merkmale = " ".join([titel, *(angebot.get("tags") or []), *(angebot.get("job_types") or [])])
    if not (PRAKTIKUM.search(merkmale) or PFLICHTPRAKTIKUM.search(titel)):
        return "keine_praktika"

    if text is None:
        text = beschreibung_als_text(angebot.get("description") or "")
    saetze = re.split(r"[!\n]+|\.(?=\s|$)", text)
    hinweise = [satz for satz in [titel, *saetze] if PFLICHTPRAKTIKUM.search(satz)]
    if NUR_FREIWILLIG.search(f"{titel}\n{text}") or any(NEGATION.search(satz) for satz in hinweise):
        return "unklare_praktika"
    if any(PFLICHT_EXKLUSIV.search(satz) for satz in hinweise):
        return "pflichtpraktika"

    alternativ = FREIWILLIG_ALTERNATIVE.search(f"{titel}\n{text}")
    if not alternativ and (
        PFLICHTPRAKTIKUM.search(titel)
        or any(PFLICHT_BESTAETIGT.search(satz) for satz in hinweise)
        or any(re.search(r"^(?:(?:this|an?) )?internship (?:is )?required by", satz.strip(), re.I)
               for satz in hinweise)
    ):
        return "pflichtpraktika"
    if (
        PFLICHTPRAKTIKUM.search(titel)
        or any(PFLICHT_BESTAETIGT.search(satz) or PFLICHT_MOEGLICH.search(satz) for satz in hinweise)
    ):
        return "pflichtpraktikum_moeglich"
    return "unklare_praktika"


def deutscher_standort(angebot):
    # Ein Remote-Treffer mit einer Stadt im Feed kann vollständig ortsunabhängig sein.
    if angebot.get("remote") is not False:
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
    modelle = {arbeitsmodelle[wert.casefold()] for wert in re.findall(
        r"^\s*(?:arbeitsmodus|arbeitsmodell|work model)\s*:\s*"
        r"(hybrid|vor ort|on-site|onsite|remote)"
        r"(?:[ \t]+\(\d+\s+(?:tage|days)\s*/\s*(?:woche|week)\))?[ \t]*\.?[ \t]*$",
        text, re.I | re.M,
    )}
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
    if bool(bezahlt) != bool(unbezahlt):
        daten["compensation_status"] = CompensationStatus.PAID if bezahlt else CompensationStatus.UNPAID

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
    dauer_label = "tätigkeitsdauer" if FREIWILLIG_ALTERNATIVE.search(text) else "tätigkeitsdauer|dauer|duration"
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
        try:
            daten["start_date"] = datetime.strptime(
                datum, "%Y-%m-%d" if "-" in datum else "%d.%m.%Y"
            ).date()
        except ValueError:
            pass
    return daten


def angebot_aufbereiten(angebot):
    text = beschreibung_als_text(angebot.get("description") or "")
    pflichtstatus = praktikum_pruefen(angebot, text)
    if pflichtstatus not in {"pflichtpraktika", "pflichtpraktikum_moeglich"}:
        return None
    standort = deutscher_standort(angebot)
    if not standort:
        return None

    titel = angebot["title"].strip()
    kontext = " ".join([titel, *(angebot.get("tags") or [])])
    kategorien = [slug for slug, muster in KATEGORIEMUSTER.items() if muster.search(kontext)]
    url = angebot.get("url") or ""
    try:
        link = urlsplit(url)
    except ValueError:
        return None
    unternehmen = (angebot.get("company_name") or "").strip()
    if (
        not (titel and unternehmen and kategorien)
        or link.scheme != "https"
        or link.netloc != "www.arbeitnow.com"
        or not link.path.startswith("/jobs/")
        or not link.path.removeprefix("/jobs/").strip("/")
    ):
        return None

    return {
        "source": "arbeitnow",
        "external_id": angebot["slug"].strip(),
        "title": titel,
        "company_name": unternehmen,
        "location": standort,
        "category_slugs": kategorien,
        "application_url": url,
        "pflichtstatus": pflichtstatus,
        **filterdaten_lesen(text, pflichtstatus),
    }


def zwischenstand_abrufen():
    """Liest die Ergebnisse des letzten vollständigen Imports."""
    try:
        with ZWISCHENSTAND.open(encoding="utf-8") as datei:
            anzeigen = json.load(datei)
        for anzeige in anzeigen:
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
    with NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=ZWISCHENSTAND.parent,
        suffix=".tmp", delete=False,
    ) as datei:
        temp_pfad = Path(datei.name)
        try:
            json.dump(anzeigen, datei, ensure_ascii=False, default=str)
            datei.close()
            temp_pfad.replace(ZWISCHENSTAND)
        finally:
            temp_pfad.unlink(missing_ok=True)


def main():
    print("Arbeitnow-Import gestartet.", flush=True)
    anzeigen = {}
    anzahl = 0
    try:
        for angebot in angebote_abrufen():
            anzahl += 1
            if anzahl % 1000 == 0:
                print(f"{anzahl} Anzeigen verarbeitet.", flush=True)
            anzeige = angebot_aufbereiten(angebot)
            if anzeige:
                pfad = urlsplit(anzeige["application_url"]).path.rstrip("/")
                anzeigen.setdefault(pfad, anzeige)
        zwischenstand_speichern(list(anzeigen.values()))
    except ABRUFFEHLER as fehler:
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
