.bail on

PRAGMA foreign_keys = OFF;

BEGIN TRANSACTION;

CREATE TABLE internships_new (
    id INTEGER NOT NULL,
    company_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    requirements TEXT,
    location TEXT NOT NULL,
    work_model VARCHAR(6),
    duration_min_weeks INTEGER,
    duration_max_weeks INTEGER,
    duration_months INTEGER,
    compensation_status VARCHAR(6),
    compensation_amount NUMERIC(10, 2),
    start_date DATE,
    application_url TEXT,

    PRIMARY KEY (id),

    FOREIGN KEY (company_id)
        REFERENCES companies (id)
        ON DELETE RESTRICT,

    CONSTRAINT ck_internships_duration_min
        CHECK (
            duration_min_weeks IS NULL
            OR duration_min_weeks > 0
        ),

    CONSTRAINT ck_internships_duration_max
        CHECK (
            duration_max_weeks IS NULL
            OR duration_max_weeks > 0
        ),

    CONSTRAINT ck_internships_duration_order
        CHECK (
            duration_min_weeks IS NULL
            OR duration_max_weeks IS NULL
            OR duration_min_weeks <= duration_max_weeks
        ),

    CONSTRAINT ck_internships_location
        CHECK (length(trim(location)) > 0),

    CONSTRAINT ck_internships_duration_months
        CHECK (
            duration_months IS NULL
            OR duration_months > 0
        ),

    CONSTRAINT ck_internships_compensation_amount
        CHECK (
            compensation_amount IS NULL
            OR compensation_amount >= 0
        ),

    CONSTRAINT ck_internships_unpaid_amount
        CHECK (
            compensation_status != 'unpaid'
            OR compensation_amount IS NULL
            OR compensation_amount = 0
        ),

    CONSTRAINT ck_internships_paid_amount
        CHECK (
            compensation_status != 'paid'
            OR compensation_amount IS NULL
            OR compensation_amount > 0
        ),

    CONSTRAINT ck_internships_work_model
        CHECK (
            work_model IN ('onsite', 'hybrid', 'remote')
        ),

    CONSTRAINT ck_internships_compensation_status
        CHECK (
            compensation_status IN ('paid', 'unpaid')
        )
);

INSERT INTO internships_new (
    id,
    company_id,
    title,
    description,
    requirements,
    location,
    work_model,
    duration_min_weeks,
    duration_max_weeks,
    duration_months,
    compensation_status,
    compensation_amount,
    start_date,
    application_url
)
SELECT
    id,
    company_id,
    title,
    description,
    requirements,
    location,
    work_model,
    duration_min_weeks,
    duration_max_weeks,
    duration_months,
    compensation_status,
    compensation_amount,
    start_date,
    application_url
FROM internships;

DROP TABLE internships;

ALTER TABLE internships_new
RENAME TO internships;

CREATE INDEX ix_internships_company_id
ON internships (company_id);

-- Migration abbrechen, falls Fremdschlüssel verletzt sind.

CREATE TEMP TABLE migration_check (
    violations INTEGER CHECK (violations = 0)
);

INSERT INTO migration_check
SELECT COUNT(*) FROM pragma_foreign_key_check;

DROP TABLE migration_check;

COMMIT;

PRAGMA foreign_keys = ON;

PRAGMA foreign_key_check;

PRAGMA integrity_check;