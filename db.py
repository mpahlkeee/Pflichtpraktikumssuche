from contextlib import closing
from pathlib import Path
import sqlite3

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import event
from sqlalchemy.engine import Engine


# SQLAlchemy initialisieren

db = SQLAlchemy()


# Fremdschlüssel für SQLite aktivieren

@event.listens_for(Engine, "connect")
def enable_foreign_keys(connection, record):

    if isinstance(connection, sqlite3.Connection):

        cursor = connection.cursor()

        cursor.execute("PRAGMA foreign_keys=ON")

        cursor.close()


def standort_schema_migrieren(datenbankpfad):
    """Ersetzt den alten Standort-Constraint in einer vorhandenen SQLite-Datei."""
    uri = Path(datenbankpfad).resolve().as_uri() + "?mode=rw"
    with closing(sqlite3.connect(uri, uri=True)) as connection, connection:
        # Der Tabellenwechsel darf keine kaskadierenden Löschungen auslösen.
        connection.execute("PRAGMA foreign_keys=OFF")
        connection.execute("BEGIN IMMEDIATE")
        zeile = connection.execute(
            "SELECT sql FROM sqlite_schema WHERE type='table' AND name='internships'"
        ).fetchone()
        if zeile is None:
            raise ValueError("Die Tabelle internships fehlt.")

        schema = zeile[0]
        alter_constraint = "ck_internships_location CHECK (location = 'Berlin')"
        neuer_constraint = "ck_internships_location CHECK (length(trim(location)) > 0)"
        alter_standard = "location TEXT DEFAULT 'Berlin' NOT NULL"
        if neuer_constraint in schema and alter_standard not in schema:
            return False
        if alter_constraint not in schema or alter_standard not in schema:
            raise ValueError("Das Standort-Schema entspricht nicht der erwarteten Version.")

        schemaobjekte = connection.execute(
            """SELECT sql FROM sqlite_schema WHERE tbl_name='internships'
               AND type IN ('index', 'trigger') AND sql IS NOT NULL"""
        ).fetchall()
        neues_schema = (
            schema.replace("CREATE TABLE internships", "CREATE TABLE internships_neu", 1)
            .replace(alter_standard, "location TEXT NOT NULL", 1)
            .replace(alter_constraint, neuer_constraint, 1)
        )
        connection.execute(neues_schema)
        connection.execute("INSERT INTO internships_neu SELECT * FROM internships")
        connection.execute("DROP TABLE internships")
        connection.execute("ALTER TABLE internships_neu RENAME TO internships")
        for (sql,) in schemaobjekte:
            connection.execute(sql)

        if connection.execute("PRAGMA foreign_key_check").fetchone():
            raise sqlite3.IntegrityError("Die Migration hat ungültige Fremdschlüssel ergeben.")
        if connection.execute("PRAGMA integrity_check").fetchall() != [("ok",)]:
            raise sqlite3.IntegrityError("Die SQLite-Integritätsprüfung ist fehlgeschlagen.")

    return True
