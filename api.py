
from pathlib import Path

from flask import (
    Blueprint,
    jsonify,
    request,
    current_app
)

from openapi_core import OpenAPI
from openapi_core.contrib.flask import (
    FlaskOpenAPIRequest,
    FlaskOpenAPIResponse
)
from openapi_core.exceptions import OpenAPIError

from db import db
from models import Category, Internship
from imports.arbeitnow import zwischenstand_abrufen


# REST-API initialisieren

api = Blueprint("api", __name__, url_prefix="/api")


# OpenAPI-Spezifikation laden

openapi = OpenAPI.from_file_path(
    str(Path(__file__).with_name("openapi.yaml"))
)


# HTTP-Anfragen validieren

@api.before_request
def anfrage_validieren():

    try:
        openapi.validate_request(
            FlaskOpenAPIRequest(request)
        )

    except OpenAPIError as fehler:

        return jsonify({
            "error": str(fehler)
        }), 400


# HTTP-Antworten validieren

@api.after_request
def antwort_validieren(response):

    try:
        openapi.validate_response(
            FlaskOpenAPIRequest(request),
            FlaskOpenAPIResponse(response)
        )

    except OpenAPIError as fehler:

        current_app.logger.error(
            "OpenAPI-Response-Validierung fehlgeschlagen: %s",
            fehler
        )

        fehlerantwort = jsonify({
            "error": "Die API-Antwort entspricht nicht der Spezifikation."
        })

        fehlerantwort.status_code = 500

        return fehlerantwort

    return response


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

@api.get("/kategorien/")
def kategorien_abrufen():

    kategorien = db.session.execute(
        db.select(Category).order_by(Category.name)
    ).scalars().all()

    return jsonify([
        kategorie_serialisieren(kategorie)
        for kategorie in kategorien
    ])


# Alle Praktikumsanzeigen abrufen

@api.get("/praktika/")
def praktika_abrufen():

    direkte_anzeigen = db.session.execute(
        db.select(Internship).order_by(
            Internship.id.desc()
        )
    ).scalars().all()

    ergebnisse = [
        praktikum_serialisieren(anzeige)
        for anzeige in direkte_anzeigen
    ]

    # Externe Arbeitnow-Anzeigen hinzufügen

    if current_app.config["ARBEITNOW_LOKAL"]:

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
