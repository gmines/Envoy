# New Client Onboarding

Django web app for client onboarding with PDF generation, Azure Entra ID auth, and Adobe Sign integration.

## Tech Stack

- **Django** + MSAL (Azure Entra ID)
- **WeasyPrint** for PDF generation
- **Celery** + Redis for async tasks
- **PostgreSQL**
- **Nginx** (production)

## Quick Start

### 1. Environment

```bash
cp .env.example .env
# Edit .env with your Azure app credentials, DB URL, etc.
```

### 2. With Docker Compose

```bash
docker compose up -d db redis
docker compose run --rm web python manage.py migrate
docker compose run --rm web python manage.py createsuperuser  # Use oid from Entra for local dev
docker compose up -d
```

Access: http://localhost:8000 (via Nginx) or http://localhost:8000 (direct to web)

### 3. Local Development (no Docker)

```bash
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt

# Ensure PostgreSQL and Redis are running
export DATABASE_URL=postgresql://postgres:postgres@localhost:5432/onboarding
export REDIS_URL=redis://localhost:6379/0
export SECRET_KEY=dev-secret
export DEBUG=True

cd src
python manage.py migrate
python manage.py runserver
```

In another terminal:

```bash
cd src
celery -A config worker -l info
```

### 4. Azure Entra ID Setup

1. Register an app in Azure Portal → Entra ID → App registrations
2. Add redirect URI: `http://localhost:8000/auth/callback/`
3. Create a client secret
4. Set in `.env`:
   - `AZURE_CLIENT_ID`
   - `AZURE_CLIENT_SECRET`
   - `AZURE_TENANT_ID`

## Project Structure

```
src/
├── config/          # Django settings, Celery, URLs
├── audit/           # Audit trail model and middleware
├── auth_msal/       # Azure Entra ID auth
├── onboarding/      # Main app: form, PDF, submissions
└── templates/
tests/
docs/
```

## Features

- **Onboarding form** – Client data → PDF via WeasyPrint
- **MSAL auth** – Azure Entra ID login
- **Audit trail** – All actions logged, searchable in admin
- **Celery** – PDF generation async; task history and rerun in admin
- **Signatories** – Default list in admin, overrides per submission
- **PDF viewer** – In-browser view and download

## Boundaries

- Run tests before commits
- Ask before schema changes or new dependencies
- Never commit secrets, edit `node_modules/`, or modify CI config
