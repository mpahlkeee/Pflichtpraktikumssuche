from decimal import Decimal

from db import db
from models import Category, Company, Internship
from values import CompensationStatus, Role, WorkModel


# Unternehmen abrufen

def unternehmen_abrufen(user_id):
    unternehmen = db.session.execute(
        db.select(Company).filter_by(user_id=user_id)
    ).scalar_one_or_none()

    if unternehmen is None:
        raise PermissionError("Kein Unternehmen vorhanden.")

    if unternehmen.user.role != Role.COMPANY:
        raise PermissionError(
            "Keine Unternehmensberechtigung vorhanden."
        )

    return unternehmen


# Kategorie abrufen

def kategorie_abrufen(slug):
    kategorie = db.session.execute(
        db.select(Category).filter_by(slug=slug)
    ).scalar_one_or_none()

    if kategorie is None:
        raise ValueError(
            "Der Tätigkeitsbereich wurde nicht gefunden."
        )

    return kategorie


# Formulardaten übertragen

def anzeigendaten_uebertragen(anzeige, form):
    kategorie = kategorie_abrufen(form.category_slug.data)

    anzeige.title = form.title.data.strip()
    anzeige.description = form.description.data.strip()
    anzeige.requirements = (form.requirements.data or "").strip()
    anzeige.location = form.location.data
    anzeige.start_date = form.start_date.data
    anzeige.duration_months = form.duration_months.data
    anzeige.application_url = (form.application_url.data or "").strip()
    anzeige.compensation_amount = form.compensation_amount.data

    anzeige.work_model = WorkModel(form.work_model.data)

    anzeige.compensation_status = CompensationStatus(
        form.compensation_status.data
    )

    if anzeige.compensation_status == CompensationStatus.UNPAID:
        anzeige.compensation_amount = Decimal("0.00")

    anzeige.categories = [kategorie]


# Anzeige erstellen

def anzeige_erstellen(form, user_id):
    unternehmen = unternehmen_abrufen(user_id)

    anzeige = Internship(
        company_id=unternehmen.id,
    )

    try:

        anzeigendaten_uebertragen(anzeige, form)

        db.session.add(anzeige)
        db.session.commit()

    except Exception:

        db.session.rollback()
        raise

    return anzeige


def direkte_anzeigen_abfrage():
    return db.select(Internship).order_by(Internship.id.desc())


# Direkt veröffentlichte Anzeigen eines Unternehmens abrufen

def direkte_anzeigen_abrufen(unternehmen_id):
    abfrage = direkte_anzeigen_abfrage().filter_by(company_id=unternehmen_id)
    return db.session.scalars(abfrage).all()


# Alle eigenen Anzeigen abrufen

def anzeigen_abrufen(user_id):
    unternehmen = unternehmen_abrufen(user_id)

    return direkte_anzeigen_abrufen(unternehmen.id)


# Einzelne eigene Anzeige abrufen

def anzeige_abrufen(anzeige_id, user_id):
    unternehmen = unternehmen_abrufen(user_id)

    abfrage = db.select(Internship).filter_by(
        id=anzeige_id,
        company_id=unternehmen.id,
    )
    return db.session.execute(abfrage).scalar_one_or_none()


def eigene_anzeige_erfordern(anzeige_id, user_id):
    anzeige = anzeige_abrufen(anzeige_id, user_id)

    if anzeige is None:
        raise LookupError("Anzeige nicht gefunden.")
    return anzeige


# Anzeige bearbeiten

def anzeige_bearbeiten(anzeige_id, form, user_id):
    anzeige = eigene_anzeige_erfordern(anzeige_id, user_id)

    try:

        anzeigendaten_uebertragen(anzeige, form)

        db.session.commit()

    except Exception:

        db.session.rollback()
        raise

    return anzeige


# Anzeige löschen

def anzeige_loeschen(anzeige_id, user_id):
    anzeige = eigene_anzeige_erfordern(anzeige_id, user_id)

    try:

        db.session.delete(anzeige)
        db.session.commit()

    except Exception:

        db.session.rollback()
        raise

    return True
