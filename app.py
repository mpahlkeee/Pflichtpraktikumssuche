
import os
from pathlib import Path

from flask import (
    Flask,
    render_template,
    redirect,
    url_for,
    session,
    abort,
    flash,
    request
)

from flask_bootstrap import Bootstrap5

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from db import db
from models import Category, User, Company, Internship
from values import CATEGORIES, TAETIGKEITSBEREICHE, CompensationStatus, Role, WorkModel
from forms import (
    AnzeigeForm,
    AnzeigeLoeschenForm,
    BeginnFilterForm,
    LoginForm,
    RegistrierungForm,
    UnternehmensprofilForm
)

from anzeigen import (
    unternehmen_abrufen,
    anzeigen_abrufen,
    direkte_anzeigen_abrufen,
    anzeige_abrufen,
    anzeige_erstellen,
    anzeige_bearbeiten,
    anzeige_loeschen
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

VERGUETUNGSOPTIONEN = {
    CompensationStatus.PAID.value: "Bezahlt",
    CompensationStatus.UNPAID.value: "Unbezahlt",
}

ARBEITSMODELLOPTIONEN = {
    WorkModel.ONSITE.value: "Vor Ort",
    WorkModel.REMOTE.value: "Remote",
    WorkModel.HYBRID.value: "Hybrid",
}

DAUEROPTIONEN = {
    "6-8-wochen": ("6–8 Wochen", 6, 8),
    "8-12-wochen": ("8–12 Wochen", 8, 12),
    "4-monate": ("4 Monate", 16, 16),
    "5-6-monate": ("5–6 Monate", 20, 24),
}


def dauer_passt(anzeige, dauer):
    _, minimum, maximum = DAUEROPTIONEN[dauer]
    wochen_min = anzeige.duration_min_weeks
    wochen_max = anzeige.duration_max_weeks

    if anzeige.duration_months is not None:
        # Die Umrechnung gilt nur für die Suche.
        monatsdauer_in_wochen = anzeige.duration_months * 4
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

    return render_template("index.html")


@app.route("/praktika")
def praktika():

    kategorie = request.args.get("kategorie", "")
    verguetung = request.args.get("verguetung", "")
    arbeitsmodell = request.args.get("arbeitsmodell", "")
    dauer = request.args.get("dauer", "")
    beginn = request.args.get("beginn", "")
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
    abfrage = db.select(Internship).order_by(Internship.id.desc())

    anzeigen = []
    if not (ungueltige_kategorie or ungueltiger_filter or ungueltiger_beginn):
        if kategorie:
            abfrage = abfrage.where(Internship.categories.any(Category.slug == kategorie))
        if verguetung:
            abfrage = abfrage.filter_by(compensation_status=verguetung)
        if arbeitsmodell:
            abfrage = abfrage.filter_by(work_model=arbeitsmodell)

        for anzeige in db.session.execute(abfrage).scalars():
            if (
                (not dauer or dauer_passt(anzeige, dauer))
                and (
                    beginn_datum is None
                    or (anzeige.start_date is not None and anzeige.start_date >= beginn_datum)
                )
            ):
                anzeigen.append(anzeige)

    return render_template(
        "praktika.html",
        anzeigen=anzeigen,
        kategorien=CATEGORIES,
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

    anzeige = db.session.get(Internship, anzeige_id)

    if anzeige is None:
        abort(404, description="Das gesuchte Praktikum wurde nicht gefunden.")

    kategorie = request.args.get("kategorie")
    if kategorie not in TAETIGKEITSBEREICHE:
        kategorie = None

    return render_template(
        "praktikum_detail.html",
        anzeige=anzeige,
        kategorie=kategorie,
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

    return render_template("favoriten.html")


# Login

@app.route("/login", methods=["GET", "POST"])
def login():

    # Wenn der Nutzer bereits angemeldet ist,
    # direkt zur Startseite weiterleiten
    if session.get("user_id"):

        return redirect(url_for("index"))

    form = LoginForm()

    if form.validate_on_submit():

        email = form.email.data.strip().lower()

        password = form.password.data

        # Nutzer anhand der E-Mail suchen
        user = User.query.filter_by(email=email).first()

        # Login überprüfen
        if user and check_password_hash(
            user.password_hash,
            password
        ):

            # Alte Session löschen
            session.clear()

            # Nutzer anmelden
            session["user_id"] = user.id
            session["role"] = user.role.value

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
        existing_user = User.query.filter_by(
            email=email
        ).first()

        if existing_user:

            flash(
                "Diese E-Mail-Adresse ist bereits registriert.",
                "danger"
            )

            return render_template(
                "register.html",
                form=form
            )

        # Passwort verschlüsseln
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
        if form.role.data == "company":

            company = Company(
                user_id=user.id,
                name=form.company_name.data
            )

            db.session.add(company)

        # Daten speichern
        db.session.commit()

        # Alte Session löschen
        session.clear()

        # Nutzer direkt anmelden
        session["user_id"] = user.id
        session["role"] = user.role.value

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

        if request.method == "POST" and form.validate():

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


# Anwendung starten

if __name__ == "__main__":

    app.run(debug=True)
