import os
from pathlib import Path

from flask import Flask, abort, flash, jsonify, redirect, render_template, request, session, url_for
from flask_bootstrap import Bootstrap5
from openapi_core import OpenAPI
from openapi_core.contrib.flask import FlaskOpenAPIRequest
from openapi_core.contrib.flask.decorators import FlaskOpenAPIViewDecorator
from sqlalchemy import or_
from werkzeug.security import check_password_hash, generate_password_hash

from anzeigen import (
    anzeige_abrufen,
    anzeige_bearbeiten,
    anzeige_erstellen,
    anzeige_loeschen,
    anzeigen_abrufen,
    direkte_anzeigen_abfrage,
    direkte_anzeigen_abrufen,
    unternehmen_abrufen,
)
from db import db
from forms import (
    AnzeigeForm,
    AnzeigeLoeschenForm,
    BeginnFilterForm,
    FavoritenAktionForm,
    LoginForm,
    RegistrierungForm,
    UnternehmensprofilForm,
)
from imports.arbeitnow import ZWISCHENSTAND, zwischenstand_abrufen
from models import Category, Company, ExternalFavorite, Favorite, Internship, User
from values import (
    ARBEITSMODELLOPTIONEN,
    CATEGORIES,
    TAETIGKEITSBEREICHE,
    VERGUETUNGSOPTIONEN,
    Role,
    standort_anzeige,
    standort_schluessel,
)


# Flask-Initialisierung

app = Flask(__name__)

app.config["SECRET_KEY"] = (
    os.environ.get("SECRET_KEY")
    or "dev-secret-key-change-me"
)

app.config["SQLALCHEMY_DATABASE_URI"] = (
    f"sqlite:///{Path(app.root_path) / 'database.db'}"
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["ARBEITNOW_LOKAL"] = os.environ.get("PRAKTIFY_ARBEITNOW_LOKAL", "1") == "1"

if app.config["ARBEITNOW_LOKAL"] and not ZWISCHENSTAND.is_file():
    print(
        "Arbeitnow: Noch kein vollständiger Import vorhanden. "
        "Der Import startet mit venv/bin/python -m imports.arbeitnow.",
        flush=True,
    )


# Datenbank und Bootstrap initialisieren

db.init_app(app)

bootstrap = Bootstrap5(app)


# Datenbanktabellen und Tätigkeitsbereiche anlegen

with app.app_context():

    db.create_all()

    for slug, name in CATEGORIES:

        kategorie = db.session.execute(
            db.select(Category).filter_by(slug=slug)
        ).scalar_one_or_none()

        if kategorie is None:

            kategorie = Category(
                slug=slug,
                name=name
            )

            db.session.add(kategorie)

    db.session.commit()


# Allgemeine Seiten

DAUEROPTIONEN = {
    "6-8-wochen": ("6–8 Wochen", 6, 8),
    "8-12-wochen": ("8–12 Wochen", 8, 12),
    "4-monate": ("4 Monate", 16, 16),
    "5-6-monate": ("5–6 Monate", 20, 24),
}


def dauer_passt(dauer, monate, wochen_min=None, wochen_max=None):
    _, minimum, maximum = DAUEROPTIONEN[dauer]

    if monate is not None:
        # Die Umrechnung gilt nur für die Suche.
        monatsdauer_in_wochen = monate * 4
        if wochen_min is not None and monatsdauer_in_wochen < wochen_min:
            return False
        if wochen_max is not None and monatsdauer_in_wochen > wochen_max:
            return False
        if wochen_min is None or wochen_max is None:
            return minimum <= monatsdauer_in_wochen <= maximum

    return (
        wochen_min is not None
        and wochen_max is not None
        and minimum <= wochen_min <= wochen_max <= maximum
    )


@app.route("/")
def index():

    return render_template("index.html", kategorien=CATEGORIES)


def externe_anzeige_fuer_template(anzeige):
    return {
        **anzeige,
        "company": {"name": anzeige["company_name"]},
        "categories": [
            {"name": TAETIGKEITSBEREICHE[slug]} for slug in anzeige["category_slugs"]
        ],
        "compensation_amount": anzeige.get("compensation_amount"),
    }


def suchbegriff_passt(anzeige, suchbegriffe):
    felder = [
        anzeige.get("title", ""),
        anzeige.get("company_name", ""),
        anzeige.get("location", ""),
    ]
    felder.extend(TAETIGKEITSBEREICHE.get(slug, "") for slug in anzeige.get("category_slugs", []))
    suchtext = " ".join(felder).casefold()
    return all(begriff.casefold() in suchtext for begriff in suchbegriffe)


@app.route("/praktika")
def praktika():

    suchbegriff = request.args.get("suche", "").strip()
    suchbegriffe = suchbegriff.split()
    kategorie = request.args.get("kategorie", "")
    verguetung = request.args.get("verguetung", "")
    arbeitsmodell = request.args.get("arbeitsmodell", "")
    dauer = request.args.get("dauer", "")
    beginn = request.args.get("beginn", "")
    standort = standort_schluessel(request.args.get("standort", ""))
    standortvarianten = {}
    gespeicherte_standorte = db.session.scalars(
        db.select(Internship.location).distinct().order_by(Internship.location)
    )
    for ort in gespeicherte_standorte:
        standortvarianten.setdefault(standort_schluessel(ort), []).append(ort)
    beginn_datum = None
    ungueltiger_beginn = False
    if beginn:
        beginn_form = BeginnFilterForm(request.args)
        if beginn_form.validate() and str(beginn_form.beginn.data) == beginn:
            beginn_datum = beginn_form.beginn.data
        else:
            ungueltiger_beginn = True

    ungueltige_kategorie = bool(kategorie) and kategorie not in TAETIGKEITSBEREICHE
    ungueltiger_filter = (
        (verguetung and verguetung not in VERGUETUNGSOPTIONEN)
        or (arbeitsmodell and arbeitsmodell not in ARBEITSMODELLOPTIONEN)
        or (dauer and dauer not in DAUEROPTIONEN)
    )
    abfrage = direkte_anzeigen_abfrage()
    for begriff in suchbegriffe:
        muster = (
            "%"
            + begriff.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
            + "%"
        )
        abfrage = abfrage.where(or_(
            Internship.title.ilike(muster, escape="\\"),
            Internship.company.has(Company.name.ilike(muster, escape="\\")),
            Internship.location.ilike(muster, escape="\\"),
            Internship.description.ilike(muster, escape="\\"),
            Internship.categories.any(Category.name.ilike(muster, escape="\\")),
        ))

    anzeigen = []
    ergebnisse_vollstaendig = True
    standorte = {
        schluessel: standort_anzeige(varianten[0])
        for schluessel, varianten in standortvarianten.items()
        if schluessel
    }
    if not (ungueltige_kategorie or ungueltiger_filter or ungueltiger_beginn):
        if standort:
            abfrage = abfrage.where(
                Internship.location.in_(standortvarianten.get(standort, []))
            )
        if kategorie:
            abfrage = abfrage.where(Internship.categories.any(Category.slug == kategorie))
        if verguetung:
            abfrage = abfrage.filter_by(compensation_status=verguetung)
        if arbeitsmodell:
            abfrage = abfrage.filter_by(work_model=arbeitsmodell)

        for anzeige in db.session.execute(abfrage).scalars():
            if (
                (not dauer or dauer_passt(
                    dauer, anzeige.duration_months,
                    anzeige.duration_min_weeks, anzeige.duration_max_weeks,
                ))
                and (
                    beginn_datum is None
                    or anzeige.start_date == beginn_datum
                )
            ):
                anzeigen.append(anzeige)

        if app.config["ARBEITNOW_LOKAL"]:
            externe_anzeigen = zwischenstand_abrufen()
            ergebnisse_vollstaendig = externe_anzeigen is not None
            for anzeige in externe_anzeigen or []:
                ort = standort_schluessel(anzeige["location"])
                standorte.setdefault(ort, anzeige["location"])
                start_datum = anzeige.get("start_date")
                if (
                    (not suchbegriffe or suchbegriff_passt(anzeige, suchbegriffe))
                    and (not standort or standort == ort)
                    and (not kategorie or kategorie in anzeige["category_slugs"])
                    and (not verguetung or verguetung == anzeige.get("compensation_status"))
                    and (not arbeitsmodell or arbeitsmodell == anzeige.get("work_model"))
                    and (not dauer or dauer_passt(
                        dauer, anzeige.get("duration_months"),
                        anzeige.get("duration_min_weeks"), anzeige.get("duration_max_weeks"),
                    ))
                    and (beginn_datum is None or start_datum == beginn_datum)
                ):
                    anzeigen.append(externe_anzeige_fuer_template(anzeige))

    benutzer_id = session.get("user_id")
    benutzer = db.session.get(User, benutzer_id) if benutzer_id else None
    gespeicherte_anzeigen_ids = set()
    gespeicherte_externe_ids = set()
    if benutzer is not None and benutzer.role == Role.STUDENT:
        gespeicherte_anzeigen_ids = set(db.session.scalars(
            db.select(Favorite.internship_id).where(Favorite.user_id == benutzer.id)
        ))
        gespeicherte_externe_ids = set(db.session.scalars(
            db.select(ExternalFavorite.external_id).where(
                ExternalFavorite.user_id == benutzer.id
            )
        ))

    return render_template(
        "praktika.html",
        anzeigen=anzeigen,
        gespeicherte_anzeigen_ids=gespeicherte_anzeigen_ids,
        gespeicherte_externe_ids=gespeicherte_externe_ids,
        favoriten_form=FavoritenAktionForm(),
        suchbegriff=suchbegriff,
        ergebnisse_vollstaendig=ergebnisse_vollstaendig,
        kategorien=CATEGORIES,
        standorte=dict(sorted(standorte.items())),
        standort=standort,
        kategorie=kategorie,
        ungueltige_kategorie=ungueltige_kategorie,
        verguetung=verguetung,
        verguetungsoptionen=VERGUETUNGSOPTIONEN,
        arbeitsmodell=arbeitsmodell,
        arbeitsmodelloptionen=ARBEITSMODELLOPTIONEN,
        dauer=dauer,
        daueroptionen=DAUEROPTIONEN,
        beginn=beginn,
        ungueltiger_beginn=ungueltiger_beginn,
        ungueltiger_filter=ungueltiger_filter,
    )


@app.route("/praktikum/<int:anzeige_id>")
def praktikum_detail(anzeige_id):

    return praktikum_detail_rendern(db.session.get(Internship, anzeige_id))


@app.route("/praktikum/arbeitnow/<slug>")
def praktikum_detail_extern(slug):
    anzeige = None
    arbeitnow_nicht_verfuegbar = False
    if app.config["ARBEITNOW_LOKAL"]:
        anzeigen = zwischenstand_abrufen()
        if anzeigen is None:
            arbeitnow_nicht_verfuegbar = True
        else:
            anzeige = next(
                (eintrag for eintrag in anzeigen if eintrag["external_id"] == slug),
                None,
            )

    gespeichertes_fallback = False
    if anzeige is None:
        benutzer = db.session.get(User, session.get("user_id")) if session.get("user_id") else None
        gespeicherter_favorit = (
            db.session.get(ExternalFavorite, (benutzer.id, slug))
            if benutzer is not None and benutzer.role == Role.STUDENT
            else None
        )
        if gespeicherter_favorit is None:
            if arbeitnow_nicht_verfuegbar:
                abort(503, description="Arbeitnow-Daten sind vorübergehend nicht verfügbar.")
            abort(404)
        anzeige = {
            "external_id": gespeicherter_favorit.external_id,
            "title": gespeicherter_favorit.title,
            "company_name": gespeicherter_favorit.company_name,
            "location": "",
            "category_slugs": [],
            "application_url": gespeicherter_favorit.application_url,
        }
        gespeichertes_fallback = True

    return praktikum_detail_rendern(
        externe_anzeige_fuer_template(anzeige),
        gespeichertes_fallback=gespeichertes_fallback,
    )


def praktikum_detail_rendern(anzeige, gespeichertes_fallback=False):
    if anzeige is None:
        abort(404, description="Das gesuchte Praktikum wurde nicht gefunden.")

    kategorie = request.args.get("kategorie")
    if kategorie not in TAETIGKEITSBEREICHE:
        kategorie = None

    benutzer_id = session.get("user_id")
    benutzer = db.session.get(User, benutzer_id) if benutzer_id else None
    ist_favorit = False
    externe_id = anzeige.get("external_id") if isinstance(anzeige, dict) else None
    if benutzer is not None and benutzer.role == Role.STUDENT:
        if externe_id:
            ist_favorit = db.session.get(
                ExternalFavorite, (benutzer.id, externe_id)
            ) is not None
        else:
            ist_favorit = db.session.get(
                Favorite, (benutzer.id, anzeige.id)
            ) is not None

    return render_template(
        "praktikum_detail.html",
        anzeige=anzeige,
        ist_favorit=ist_favorit,
        gespeichertes_fallback=gespeichertes_fallback,
        favoriten_form=FavoritenAktionForm(),
        kategorie=kategorie,
        standort=request.args.get("standort") or None,
        verguetung=request.args.get("verguetung") or None,
        arbeitsmodell=request.args.get("arbeitsmodell") or None,
        dauer=request.args.get("dauer") or None,
        beginn=request.args.get("beginn") or None,
    )


@app.errorhandler(404)
def nicht_gefunden(error):

    return render_template("404.html", fehler=error), 404


@app.route("/favoriten")
def favoriten():
    benutzer = student_benutzer_abrufen()
    if benutzer is None:
        flash("Bitte melde dich als Studierende/r an, um Favoriten zu sehen.", "warning")
        return redirect(url_for("login"))

    gespeicherte_favoriten = []
    lokale_favoriten = db.session.scalars(
        db.select(Favorite).where(Favorite.user_id == benutzer.id)
    )
    for favorit in lokale_favoriten:
        anzeige = favorit.internship
        gespeicherte_favoriten.append({
            "title": anzeige.title,
            "company_name": anzeige.company.name,
            "detail_url": url_for("praktikum_detail", anzeige_id=anzeige.id),
            "application_url": anzeige.application_url,
            "source": "lokal",
            "id": anzeige.id,
        })

    externe_favoriten = db.session.scalars(
        db.select(ExternalFavorite).where(ExternalFavorite.user_id == benutzer.id)
    )
    for favorit in externe_favoriten:
        gespeicherte_favoriten.append({
            "title": favorit.title,
            "company_name": favorit.company_name,
            "detail_url": url_for("praktikum_detail_extern", slug=favorit.external_id),
            "application_url": favorit.application_url,
            "source": "arbeitnow",
            "id": favorit.external_id,
        })

    gespeicherte_favoriten.sort(key=lambda favorit: favorit["title"].casefold())
    return render_template(
        "favoriten.html",
        favoriten=gespeicherte_favoriten,
        favoriten_form=FavoritenAktionForm(),
    )


def student_benutzer_abrufen():
    benutzer_id = session.get("user_id")
    if not benutzer_id:
        return None

    benutzer = db.session.get(User, benutzer_id)
    if benutzer is None:
        session.clear()
        return None
    if benutzer.role != Role.STUDENT:
        abort(403)
    return benutzer


def favoriten_weiterleitung(ziel, quelle, anzeige_id=None, slug=None):
    if ziel == "favoriten":
        return redirect(url_for("favoriten"))
    if ziel == "detail":
        if quelle == "arbeitnow":
            return redirect(url_for("praktikum_detail_extern", slug=slug))
        return redirect(url_for("praktikum_detail", anzeige_id=anzeige_id))
    return redirect(url_for("praktika"))


@app.route("/favoriten/lokal/<int:anzeige_id>/hinzufuegen", methods=["POST"])
def lokalen_favoriten_hinzufuegen(anzeige_id):
    benutzer = student_benutzer_abrufen()
    if benutzer is None:
        flash("Bitte melde dich an, um Favoriten zu speichern.", "warning")
        return redirect(url_for("login"))
    if not FavoritenAktionForm().validate_on_submit():
        abort(400)
    anzeige = db.session.get(Internship, anzeige_id)
    if anzeige is None:
        abort(404)
    favorit = db.session.get(Favorite, (benutzer.id, anzeige.id))
    if favorit is None:
        db.session.add(Favorite(user_id=benutzer.id, internship_id=anzeige.id))
        db.session.commit()
        flash("Praktikum wurde zu deinen Favoriten hinzugefügt.", "success")
    else:
        flash("Dieses Praktikum ist bereits gespeichert.", "info")
    return favoriten_weiterleitung(
        request.form.get("zurueck"), "lokal", anzeige_id=anzeige.id
    )


@app.route("/favoriten/lokal/<int:anzeige_id>/entfernen", methods=["POST"])
def lokalen_favoriten_entfernen(anzeige_id):
    benutzer = student_benutzer_abrufen()
    if benutzer is None:
        flash("Bitte melde dich an, um Favoriten zu verwalten.", "warning")
        return redirect(url_for("login"))
    if not FavoritenAktionForm().validate_on_submit():
        abort(400)
    favorit = db.session.get(Favorite, (benutzer.id, anzeige_id))
    if favorit is not None:
        db.session.delete(favorit)
        db.session.commit()
        flash("Praktikum wurde aus deinen Favoriten entfernt.", "success")
    return favoriten_weiterleitung(
        request.form.get("zurueck"), "lokal", anzeige_id=anzeige_id
    )


@app.route("/favoriten/arbeitnow/<slug>/hinzufuegen", methods=["POST"])
def externen_favoriten_hinzufuegen(slug):
    benutzer = student_benutzer_abrufen()
    if benutzer is None:
        flash("Bitte melde dich an, um Favoriten zu speichern.", "warning")
        return redirect(url_for("login"))
    if not FavoritenAktionForm().validate_on_submit():
        abort(400)
    if not app.config["ARBEITNOW_LOKAL"]:
        abort(404)
    externe_anzeigen = zwischenstand_abrufen()
    if externe_anzeigen is None:
        abort(503, description="Arbeitnow-Daten sind vorübergehend nicht verfügbar.")
    anzeige = next(
        (eintrag for eintrag in externe_anzeigen if eintrag["external_id"] == slug),
        None,
    )
    if anzeige is None:
        abort(404)
    if not all((anzeige.get("title"), anzeige.get("company_name"), anzeige.get("application_url"))):
        abort(400)

    favorit = db.session.get(ExternalFavorite, (benutzer.id, slug))
    if favorit is None:
        db.session.add(ExternalFavorite(
            user_id=benutzer.id,
            external_id=slug,
            title=anzeige["title"],
            company_name=anzeige["company_name"],
            application_url=anzeige["application_url"],
        ))
        db.session.commit()
        flash("Praktikum wurde zu deinen Favoriten hinzugefügt.", "success")
    else:
        flash("Dieses Praktikum ist bereits gespeichert.", "info")
    return favoriten_weiterleitung(
        request.form.get("zurueck"), "arbeitnow", slug=slug
    )


@app.route("/favoriten/arbeitnow/<slug>/entfernen", methods=["POST"])
def externen_favoriten_entfernen(slug):
    benutzer = student_benutzer_abrufen()
    if benutzer is None:
        flash("Bitte melde dich an, um Favoriten zu verwalten.", "warning")
        return redirect(url_for("login"))
    if not FavoritenAktionForm().validate_on_submit():
        abort(400)
    favorit = db.session.get(ExternalFavorite, (benutzer.id, slug))
    if favorit is not None:
        db.session.delete(favorit)
        db.session.commit()
        flash("Praktikum wurde aus deinen Favoriten entfernt.", "success")
    if request.form.get("zurueck") == "detail":
        externe_anzeigen = zwischenstand_abrufen() if app.config["ARBEITNOW_LOKAL"] else []
        if externe_anzeigen is None or not any(
            anzeige["external_id"] == slug for anzeige in externe_anzeigen
        ):
            return redirect(url_for("favoriten"))
    return favoriten_weiterleitung(
        request.form.get("zurueck"), "arbeitnow", slug=slug
    )


# Anmeldung und Registrierung

def benutzer_nach_email_abrufen(email):
    abfrage = db.select(User).filter_by(email=email.strip().lower())
    return db.session.scalars(abfrage).first()


def benutzer_anmelden(user):
    session.clear()
    session["user_id"] = user.id
    session["role"] = user.role.value

@app.route("/login", methods=["GET", "POST"])
def login():

    # Wenn der Nutzer bereits angemeldet ist,
    # direkt zur Startseite weiterleiten
    if session.get("user_id"):

        return redirect(url_for("index"))

    form = LoginForm()

    if form.validate_on_submit():

        user = benutzer_nach_email_abrufen(form.email.data)
        password = form.password.data

        # Login überprüfen
        if user and check_password_hash(
            user.password_hash,
            password
        ):

            benutzer_anmelden(user)

            flash(
                "Du bist erfolgreich angemeldet!",
                "success"
            )

            # Zur Startseite weiterleiten
            return redirect(url_for("index"))

        else:

            flash(
                "E-Mail oder Passwort ist falsch.",
                "danger"
            )

    elif request.method == "POST":

        flash("Bitte prüfe deine Eingaben.", "danger")

    return render_template("login.html", form=form)


# Registrierung

@app.route("/register", methods=["GET", "POST"])
def register():

    # Wenn der Nutzer bereits angemeldet ist,
    # direkt zur Startseite weiterleiten
    if session.get("user_id"):

        return redirect(url_for("index"))

    form = RegistrierungForm()

    if form.validate_on_submit():

        email = form.email.data.strip().lower()

        # Prüfen, ob die E-Mail bereits existiert
        existing_user = benutzer_nach_email_abrufen(email)

        if existing_user:

            flash(
                "Diese E-Mail-Adresse ist bereits registriert.",
                "danger"
            )

            return render_template(
                "register.html",
                form=form
            )

        # Passwort hashen
        password_hash = generate_password_hash(
            form.password.data
        )

        # Nutzer erstellen
        user = User(
            email=email,
            password_hash=password_hash,
            role=form.role.data
        )

        db.session.add(user)

        db.session.flush()

        # Falls sich ein Unternehmen registriert
        if form.role.data == Role.COMPANY:

            company = Company(
                user_id=user.id,
                name=form.company_name.data
            )

            db.session.add(company)

        # Daten speichern
        db.session.commit()

        benutzer_anmelden(user)

        flash(
            "Registrierung erfolgreich! Du bist jetzt angemeldet.",
            "success"
        )

        # Zur Startseite weiterleiten
        return redirect(url_for("index"))

    return render_template(
        "register.html",
        form=form
    )


# Unternehmensprofil

@app.route("/unternehmen/profil")
def eigenes_unternehmensprofil():

    user_id = session.get("user_id")

    if user_id is None:
        return redirect(url_for("login"))

    try:
        unternehmen = unternehmen_abrufen(user_id)
    except PermissionError:
        abort(403)

    return redirect(
        url_for("unternehmensprofil", unternehmen_id=unternehmen.id)
    )


@app.route("/unternehmen/<int:unternehmen_id>")
def unternehmensprofil(unternehmen_id):

    unternehmen = db.session.get(Company, unternehmen_id)

    if unternehmen is None:
        abort(404)

    ist_eigenes_profil = (
        session.get("user_id") == unternehmen.user_id
        and unternehmen.user.role == Role.COMPANY
    )

    return render_template(
        "unternehmen.html",
        unternehmen=unternehmen,
        anzeigen=direkte_anzeigen_abrufen(unternehmen.id),
        ist_eigenes_profil=ist_eigenes_profil
    )


@app.route("/unternehmen/profil/bearbeiten", methods=["GET", "POST"])
def unternehmensprofil_bearbeiten():

    user_id = session.get("user_id")

    if user_id is None:
        return redirect(url_for("login"))

    try:
        unternehmen = unternehmen_abrufen(user_id)
    except PermissionError:
        abort(403)

    form = UnternehmensprofilForm(obj=unternehmen)

    if form.validate_on_submit():
        unternehmen.name = form.name.data.strip()
        unternehmen.description = (form.description.data or "").strip() or None

        db.session.commit()

        flash("Das Unternehmensprofil wurde gespeichert.", "success")

        return redirect(
            url_for("unternehmensprofil", unternehmen_id=unternehmen.id)
        )

    return render_template(
        "unternehmen_bearbeiten.html",
        form=form,
        unternehmen=unternehmen
    )


# Praktikumsanzeigen verwalten

@app.route("/unternehmen/anzeigen")
def anzeigen_verwalten():

    user_id = session.get("user_id")

    if user_id is None:

        return redirect(url_for("login"))

    try:

        anzeigen = anzeigen_abrufen(user_id)

    except PermissionError:

        abort(403)

    return render_template(
        "anzeigen_verwalten.html",
        anzeigen=anzeigen
    )


# Praktikumsanzeige erstellen

@app.route(
    "/unternehmen/anzeigen/erstellen",
    methods=["GET", "POST"]
)
def erstellen():

    user_id = session.get("user_id")

    if user_id is None:

        return redirect(url_for("login"))

    try:

        unternehmen_abrufen(user_id)

        form = AnzeigeForm()

        if form.validate_on_submit():

            anzeige_erstellen(
                form,
                user_id
            )

            flash(
                "Die Praktikumsanzeige wurde erstellt.",
                "success"
            )

            return redirect(
                url_for("anzeigen_verwalten")
            )

    except PermissionError:

        if session.get("role") == Role.STUDENT.value:
            flash(
                "Nur Unternehmen sind berechtigt, Praktikumsangebote zu erstellen.",
                "warning"
            )
            return redirect(url_for("index"))

        abort(403)

    return render_template(
        "anzeige_erstellen.html",
        form=form
    )


# Praktikumsanzeige bearbeiten

@app.route(
    "/unternehmen/anzeigen/<int:anzeige_id>/bearbeiten",
    methods=["GET", "POST"]
)
def bearbeiten(anzeige_id):

    user_id = session.get("user_id")

    if user_id is None:

        return redirect(url_for("login"))

    try:

        anzeige = anzeige_abrufen(
            anzeige_id,
            user_id
        )

        if anzeige is None:

            abort(404)

        if request.method == "POST":

            form = AnzeigeForm()

            if form.validate():

                anzeige_bearbeiten(
                    anzeige_id,
                    form,
                    user_id
                )

                flash(
                    "Die Änderungen wurden gespeichert.",
                    "success"
                )

                return redirect(
                    url_for("anzeigen_verwalten")
                )

        else:

            form = AnzeigeForm(obj=anzeige)

            if anzeige.categories:

                form.category_slug.data = (
                    anzeige.categories[0].slug
                )

    except PermissionError:

        abort(403)

    except LookupError:

        abort(404)

    return render_template(
        "anzeige_bearbeiten.html",
        form=form,
        anzeige=anzeige
    )


# Löschen einer Praktikumsanzeige bestätigen

@app.route(
    "/unternehmen/anzeigen/<int:anzeige_id>/loeschen-bestaetigen"
)
def loeschen_bestaetigen(anzeige_id):

    user_id = session.get("user_id")

    if user_id is None:

        return redirect(url_for("login"))

    try:

        anzeige = anzeige_abrufen(
            anzeige_id,
            user_id
        )

        if anzeige is None:

            abort(404)

    except PermissionError:

        abort(403)

    form = AnzeigeLoeschenForm()

    return render_template(
        "anzeige_loeschen.html",
        anzeige=anzeige,
        form=form
    )


# Praktikumsanzeige löschen

@app.route(
    "/unternehmen/anzeigen/<int:anzeige_id>/loeschen",
    methods=["POST"]
)
def loeschen(anzeige_id):

    user_id = session.get("user_id")

    if user_id is None:

        return redirect(url_for("login"))

    form = AnzeigeLoeschenForm()

    if not form.validate():

        abort(400)

    try:

        anzeige_loeschen(
            anzeige_id,
            user_id
        )

    except PermissionError:

        abort(403)

    except LookupError:

        abort(404)

    flash(
        "Die Praktikumsanzeige wurde gelöscht.",
        "success"
    )

    return redirect(
        url_for("anzeigen_verwalten")
    )


# Logout

@app.route("/logout")
def logout():

    # Session löschen
    session.clear()

    flash(
        "Du wurdest erfolgreich abgemeldet.",
        "success"
    )

    return redirect(url_for("index"))


# REST-API und OpenAPI-Validierung

class PraktifyOpenAPIRequest(FlaskOpenAPIRequest):

    @property
    def method(self):

        # Flask bedient HEAD über die GET-Route.
        return "get" if self.request.method == "HEAD" else super().method


class ApiAnfragefehler:

    def __call__(self, fehler):

        return app.make_response((jsonify({"error": str(fehler[0])}), 400))


class ApiValidierung(FlaskOpenAPIViewDecorator):

    def handle_response(self, request, response, errors_handler):

        # Fehler der Antwortvalidierung als Serverfehler behandeln.
        return super().handle_response(request, response, self.antwortfehler)

    def antwortfehler(self, fehler):

        app.logger.error(
            "OpenAPI-Response-Validierung fehlgeschlagen: %s",
            fehler[0]
        )

        antwort = jsonify({
            "error": "Die API-Antwort entspricht nicht der Spezifikation."
        })
        antwort.status_code = 500

        return antwort


openapi = OpenAPI.from_path(Path(__file__).with_name("openapi.yaml"))
openapi_validiert = ApiValidierung(
    openapi,
    request_cls=PraktifyOpenAPIRequest,
    errors_handler_cls=ApiAnfragefehler
)


# Tätigkeitsbereich serialisieren

def kategorie_serialisieren(kategorie):

    return {
        "id": kategorie.id,
        "slug": kategorie.slug,
        "name": kategorie.name
    }


# Direkte Praktikumsanzeige serialisieren

def praktikum_serialisieren(anzeige):

    return {
        "id": anzeige.id,
        "source": "direct",
        "title": anzeige.title,
        "description": anzeige.description,
        "company": anzeige.company.name,
        "location": anzeige.location,
        "requirements": anzeige.requirements,

        "categories": [
            kategorie_serialisieren(kategorie)
            for kategorie in anzeige.categories
        ],

        "work_model": (
            anzeige.work_model.value
            if anzeige.work_model is not None
            else None
        ),

        "compensation_status": (
            anzeige.compensation_status.value
            if anzeige.compensation_status is not None
            else None
        ),

        "compensation_amount": (
            float(anzeige.compensation_amount)
            if anzeige.compensation_amount is not None
            else None
        ),

        "duration_months": anzeige.duration_months,
        "duration_min_weeks": anzeige.duration_min_weeks,
        "duration_max_weeks": anzeige.duration_max_weeks,

        "start_date": (
            anzeige.start_date.isoformat()
            if anzeige.start_date is not None
            else None
        ),

        "application_url": anzeige.application_url
    }


# Externe Praktikumsanzeige serialisieren

def externes_praktikum_serialisieren(anzeige, kategorien):

    return {
        "id": anzeige["external_id"],
        "source": "arbeitnow",
        "title": anzeige["title"],
        "description": None,
        "company": anzeige["company_name"],
        "location": anzeige["location"],
        "requirements": None,

        "categories": [
            kategorien[slug]
            for slug in anzeige["category_slugs"]
            if slug in kategorien
        ],

        "work_model": anzeige.get("work_model"),
        "compensation_status": anzeige.get("compensation_status"),
        "compensation_amount": None,

        "duration_months": anzeige.get("duration_months"),
        "duration_min_weeks": anzeige.get("duration_min_weeks"),
        "duration_max_weeks": anzeige.get("duration_max_weeks"),

        "start_date": (
            anzeige["start_date"].isoformat()
            if anzeige.get("start_date") is not None
            else None
        ),

        "application_url": anzeige["application_url"]
    }


# Alle Tätigkeitsbereiche abrufen

@app.route("/api/kategorien/")
@openapi_validiert
def kategorien_abrufen():

    kategorien = db.session.scalars(db.select(Category).order_by(Category.name))

    return jsonify([
        kategorie_serialisieren(kategorie)
        for kategorie in kategorien
    ])


# Alle Praktikumsanzeigen abrufen

@app.route("/api/praktika/")
@openapi_validiert
def praktika_abrufen():

    direkte_anzeigen = db.session.scalars(direkte_anzeigen_abfrage()).all()

    ergebnisse = [
        praktikum_serialisieren(anzeige)
        for anzeige in direkte_anzeigen
    ]

    # Externe Arbeitnow-Anzeigen hinzufügen

    if app.config["ARBEITNOW_LOKAL"]:

        externe_anzeigen = zwischenstand_abrufen()

        if externe_anzeigen is None:

            return jsonify({
                "error": "Arbeitnow-Daten sind vorübergehend nicht verfügbar."
            }), 503

        kategorien = {
            kategorie.slug: kategorie_serialisieren(kategorie)
            for kategorie in db.session.scalars(
                db.select(Category)
            )
        }

        for anzeige in externe_anzeigen:

            ergebnisse.append(
                externes_praktikum_serialisieren(
                    anzeige,
                    kategorien
                )
            )

    return jsonify(ergebnisse)


# Anwendung starten

if __name__ == "__main__":

    app.run(debug=True)
