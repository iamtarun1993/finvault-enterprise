# FinVault Backend

The backend is a FastAPI service for user registration and login. It persists
users in PostgreSQL using SQLAlchemy and issues signed JWT access tokens after
successful login.

## Requirements

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/)
- PostgreSQL 17 (or a compatible PostgreSQL server)

## Configuration

Set these environment variables before starting the backend:

| Variable | Purpose |
| --- | --- |
| `POSTGRES_USER` | PostgreSQL user |
| `POSTGRES_PASSWORD` | PostgreSQL password |
| `POSTGRES_DB` | Database name |
| `POSTGRES_PORT` | PostgreSQL port; defaults to `5432` |
| `JWT_SECRET_KEY` | Secret used to sign access tokens |
| `BACKEND_PORT` | HTTP port when using the `dev` script; defaults to `8001` |

The database host is currently `localhost`. From the repository root, the
included Compose file starts PostgreSQL on the configured port:

```powershell
docker compose up -d postgres
```

The backend creates the configured database if it is missing and creates its
tables at application startup. It does not currently run schema migrations.

## Install and run

From the `backend` directory:

```powershell
uv sync
uv run dev
```

The API listens on `http://127.0.0.1:8001` by default. Interactive API
documentation is available at `/docs`, and `GET /api/health` reports service
health.

## Authentication API

Routes are prefixed with `/api/auth`.

### Register

`POST /api/auth/register` accepts an email, password, and full name:

```json
{
  "email": "user@example.com",
  "password": "your-password",
  "full_name": "Example User"
}
```

The response contains the new user's email and full name. Passwords are
hashed before storage and are not included in the response. Registering an
existing email returns HTTP `400`.

### Log in

`POST /api/auth/login` accepts an email and password:

```json
{
  "email": "user@example.com",
  "password": "your-password"
}
```

A successful login returns an `access_token` JWT with a 30-minute lifetime.
Invalid credentials return HTTP `401`.

Keep `JWT_SECRET_KEY` and database credentials private; do not commit them.

See [CHANGELOG.md](CHANGELOG.md) for backend-specific documentation history.
