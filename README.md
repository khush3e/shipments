# shipmenets

FastAPI + PostgreSQL boilerplate.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

## Run

```bash
uvicorn app.main:app --reload
```

## Test

```bash
pytest
```

## Structure

```
app/
  api/routes/   # route modules
  core/         # config/settings
  db/           # database session setup
  models/       # SQLAlchemy models
  schemas/      # Pydantic schemas
  main.py       # app entrypoint
tests/
```
