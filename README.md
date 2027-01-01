# FinVault Enterprise

FinVault Enterprise is a financial-data application composed of two Python
services:

- **Backend** (`backend/`): a FastAPI service for user registration and login,
  backed by PostgreSQL.
- **Agent** (`agent/`): a FastAPI service that ingests financial-report PDFs
  and answers questions using retrieval-augmented generation (RAG), Qdrant,
  and language-model providers.
- **Frontend** (`frontend/`): reserved for the application UI; it does not
  currently contain an implementation.

## Repository layout

```text
finvault-enterprise/
├── agent/       # PDF ingestion and financial question-answering API
├── backend/     # User authentication API and PostgreSQL persistence
├── frontend/    # Frontend placeholder
├── docker-compose.yaml
└── README.md
```

See the [backend README](backend/README.md) and
[agent README](agent/README.md) for service-specific setup and API details.

## Prerequisites

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/)
- Docker Compose and PostgreSQL for the backend
- A reachable Qdrant instance and provider credentials for the agent

## Run the services

### Backend

Create a root `.env` file with `POSTGRES_USER`, `POSTGRES_PASSWORD`,
`POSTGRES_DB`, and optionally `POSTGRES_PORT` (defaults to `5432`). Set
`JWT_SECRET_KEY` in the backend process environment as well. Start PostgreSQL
from the repository root:

```powershell
docker compose up -d postgres
```

Then run the API:

```powershell
cd backend
uv sync
uv run dev
```

The backend listens on port `8001` by default. Its interactive API docs are at
`http://127.0.0.1:8001/docs`.

### Agent

Configure the agent's required provider and Qdrant variables in `agent/.env`,
as described in [agent/README.md](agent/README.md), then run:

```powershell
cd agent
uv sync
uv run uvicorn app.main:app --reload
```

The agent listens on `http://127.0.0.1:8000`; its interactive API docs are at
`/docs`.

Keep secrets in environment files and do not commit them.
