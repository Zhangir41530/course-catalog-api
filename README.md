# Course Catalog API

FastAPI service backed by PostgreSQL (`course_catalog`), SQLAlchemy 2, and Alembic migrations.

## Setup (Windows / PowerShell)

Create and activate a virtual environment, then install dependencies with `python -m venv .venv`, `.\.venv\Scripts\Activate.ps1`, and `python -m pip install -r requirements.txt` (if SQLAlchemy wheel DLLs are blocked by local policy, run `python -m pip install --force-reinstall --no-binary sqlalchemy sqlalchemy`). Configure `.env` from `.env.example` with `DATABASE_URL=postgresql+psycopg://catalog_app:change-me@localhost:5432/course_catalog` and `SQL_ECHO=false`.

## Migrations & Checks

Run `python -m alembic upgrade head` to apply migrations, `python -m alembic downgrade -1` to roll back one revision, `python check_models.py` to verify models against database constraints and indexes, `python try_errors.py` to test API constraint error mapping (`409`/`404`/`422`), and `python try_roundtrip.py` to test database roundtrip operations and cleanup.

## Run Server

Start the development server using `python -m fastapi dev main.py`.