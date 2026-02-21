# Setup Guide

## Prerequisites

- Python 3.11+
- PostgreSQL 14+
- Redis
- Azure Entra ID app registration (for auth)

## Environment Variables

See `.env.example` for all required variables. Key ones:

| Variable | Description |
|----------|-------------|
| `SECRET_KEY` | Django secret (generate with `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`) |
| `DATABASE_URL` | PostgreSQL connection string |
| `REDIS_URL` | Redis connection string |
| `AZURE_CLIENT_ID` | Entra app ID |
| `AZURE_CLIENT_SECRET` | Entra app secret |
| `AZURE_TENANT_ID` | Entra tenant ID |

## Database Migrations

```bash
cd src
python manage.py makemigrations
python manage.py migrate
```

## Creating a Superuser (Local Dev)

For local dev without Entra, create an `EntraUser` with a dummy `oid`:

```bash
python manage.py shell
>>> from auth_msal.models import EntraUser
>>> u = EntraUser.objects.create_superuser(oid="local-dev-oid", email="admin@localhost")
```

Then use `/admin/` to manage the app. For full MSAL flow, configure Azure and use `/auth/login/`.
