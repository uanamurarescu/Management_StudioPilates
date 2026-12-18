# Pilates Studio Management System

## Description

This project is a relational database built with Python and SQL for managing a professional Pilates studio. It models realistic situations, such as equipment inventories and different Pilates training methods.

The schema has 10 connected tables that cover the main areas of the business:

- **Core entities:** clients, trainers and sessions.
- **Operations:** user accounts, activity logs and bookings.
- **Finance and inventory:** payments, subscriptions and equipment.

Foreign keys link the tables and keep the data consistent. A Flask web interface connects the database to a simple frontend. Python scripts generate large sets of test data, and a benchmark compares query times with and without indexes.

A separate technical report covers the full business logic and the implementation phases; it is not public.

All data is generated with Faker. No real personal data is used.

## What it does

- **Database:** 10 related tables in MariaDB, with foreign keys, 2 triggers, 1 stored procedure and 9 indexes.
- **Web app:** create, read, update and delete for 7 tables, plus a quick search. Some tables limit which fields can be edited.
- **Data scripts:** test data generation, CSV import and export, and reports as CSV, JSON and PDF with charts.
- **Benchmark:** 9 queries timed with and without indexes, 30 runs each.

## Tech stack

- **Database:** SQL, MariaDB, Docker
- **Backend:** Python, Flask
- **Frontend:** HTML5, CSS3, Jinja2 templates
- **Reports:** Matplotlib, ReportLab
- **Development tools:** PyCharm for development, DataGrip for SQL queries and schema visualization

## Database

| Table | Content |
| --- | --- |
| `Clienti` | clients |
| `Antrenori` | trainers and their feedback score |
| `Sesiuni` | Pilates sessions, each led by a trainer |
| `Programari` | bookings; links clients and sessions (many-to-many) |
| `Abonamente` | subscriptions |
| `Plati` | payments |
| `userC` | user accounts |
| `Review` | client reviews for trainers |
| `Echipamente` | equipment and its condition |
| `user_log` | user actions |

- `trg_active_sub_before_insert` rejects a subscription whose status is not `DA` or `NU`.
- `trg_after_review_insert` recalculates the trainer's average score after each review.
- `booking_session` creates a subscription and several bookings from one JSON list.

## How to run

You need Python 3 and Docker.

1. Copy `.env.example` to `.env` and set your own passwords.
2. Start the database and install the libraries:

```
docker compose up -d
pip install -r requirements.txt
```

3. From the project root, create the tables and fill them with test data:

```
python -m scripts.init_db
python -m scripts.seed
```

4. Start the web app and open http://127.0.0.1:5000:

```
python flask_app/web.py
```

Optional scripts, also run from the project root:

| Command | Result |
| --- | --- |
| `python -m scripts.test_triggers` | checks the triggers |
| `python -m scripts.booking_service` | calls the stored procedure |
| `python -m scripts.add_indexes` | creates the indexes |
| `python -m scripts.perf_bench` | runs the benchmark and draws the chart |
| `python -m scripts.reports` | writes the reports to `exports/` |

## Project structure

```
app/          database connection
flask_app/    web app: routes, templates, styles
scripts/      data, reports and benchmark scripts
sql/          schema, triggers, stored procedure
```

## Security

- Values are sent to the database as query parameters.
- Table names, and the column name used in search, are checked against a whitelist.
- Passwords are hashed with bcrypt before they are saved, both in the web app and in the generated test data.
- Database credentials are read from `.env`, which is not in the repository.

## Scope and next steps
 
This is a learning project focused on database design, so it is meant to run locally with generated data. Planned improvements for a production version:
 
- **Authentication:** add user login and roles to the web app. All pages are currently open to anyone with access to it.
- **Form protection:** add CSRF tokens.
- **Encryption:** extend the schema so that client data can be stored encrypted. `scripts/security_setup.py` contains the first version of this step.
- **Configuration:** replace the development settings (debug mode, fixed secret key, `root` database user) with production ones.
