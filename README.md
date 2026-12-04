# RAGUP

**Your knowledge. Your AI. Your answers.**

RAGUP is a learning-first, multi-tenant Retrieval-Augmented Generation (RAG) platform. Individuals and organisations will be able to turn documents, books, websites, and product catalogues into searchable knowledge bases and publish grounded AI assistants.

## Project status

- [x] Phase 1 foundation: repository structure, Python tooling, Django and FastAPI entry points, Docker Compose, environment configuration, tests, and CI.
- [ ] Phase 2: Django application, authentication, workspaces, and knowledge-base management.
- [ ] Phase 3: FastAPI service foundations and API contracts.
- [ ] Phase 4: PostgreSQL data model and pgvector.
- [ ] Phase 5: document ingestion and extraction.
- [ ] Phase 6: embeddings and vector retrieval.
- [ ] Phase 7: grounded RAG chat and citations.
- [ ] Phase 8: background processing with Celery and Redis.
- [ ] Phase 9: advanced retrieval and evaluation.
- [ ] Phase 10: website and catalogue ingestion.
- [ ] Phase 11: public assistants, embedding, and analytics.
- [ ] Phase 12: production hardening and deployment.

## Architecture

- **Django** (frontend/): server-rendered web application, user experience, authentication, workspaces, and product management.
- **FastAPI** (backend/): Python API for ingestion, retrieval, embeddings, and RAG workflows.
- **PostgreSQL**: relational application data; pgvector will be introduced in the database phase.
- **Redis**: reserved for asynchronous jobs and caching in later phases.
- **Gemini**: initial LLM and embedding provider. Provider integration is intentionally deferred until the RAG phases.

Django and FastAPI are separate applications with separate responsibilities. They will use authenticated service-to-service communication when integration is introduced.

## Requirements

- Python 3.12+
- Docker Desktop with Docker Compose
- Git
- An editor such as VS Code

## Quick start with Docker

1. Copy the environment template:

   ```bash
   cp .env.example .env
   ```

   On Windows PowerShell:

   ```powershell
   Copy-Item .env.example .env
   ```

2. Start the development services:

   ```bash
   docker compose up --build
   ```

3. Open:
   - Django: http://localhost:8000
   - FastAPI docs: http://localhost:8001/docs
   - FastAPI health endpoint: http://localhost:8001/health

The initial Django page is a foundation placeholder. Application features are built in Phase 2. PostgreSQL and Redis are available as infrastructure services; database migrations and background workers are introduced in later phases.

Stop services with `docker compose down`. Add `-v` only when you intentionally want to delete local database and Redis volumes.

## Run checks locally

Create and activate a virtual environment, then install the project:

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

Run tests and lint checks:

```bash
pytest
ruff check .
ruff format --check .
```

## Phase 1 learning outcomes

By the end of this phase, you should be able to:

1. Explain the purpose of a Python virtual environment and dependency manifest.
2. Navigate a Python monorepo and identify the Django and FastAPI entry points.
3. Explain environment-based configuration and why secrets do not belong in Git.
4. Start and stop services using Docker Compose.
5. Run automated tests and lint checks.
6. Describe the responsibility boundary between the web application and AI API.

See the Phase 1 guide at docs/learning/phase-01-foundation.md for the hands-on walkthrough.

## Development principles

- Keep Django and FastAPI responsibilities separate.
- Keep secrets in environment variables; never commit real credentials.
- Validate inputs at application boundaries.
- Test meaningful behaviour, not only whether files import.
- Keep every phase small enough to understand, verify, and document.
- All completed project changes are pushed to main.

## License

A license has not yet been selected. Until one is added, all rights are reserved by the repository owner.
