# RAGUP

**A hands-on journey into Python, backend engineering and Retrieval-Augmented Generation.**

RAGUP is my personal learning and development project. I am building it from the ground up to deepen my practical understanding of Python, Django, FastAPI, Docker and Retrieval-Augmented Generation (RAG).

Rather than following tutorials alone, I am using one evolving codebase to explore the engineering decisions behind a RAG application: document ingestion, text extraction, chunking, embeddings, vector search, retrieval, context assembly and grounded AI responses.

**RAGUP is the project I am building to learn these technologies. It is not a learning platform or a product intended to teach users.**

## Learning and project goals

Through the project, I aim to:

- Strengthen my Python skills through practical implementation.
- Learn how to structure and build a Django web application.
- Understand when and how to use FastAPI for separate API services.
- Implement the stages of a Retrieval-Augmented Generation pipeline.
- Integrate Gemini as the initial AI provider.
- Use PostgreSQL and pgvector for application data and vector search.
- Build a reproducible local development environment with Docker.
- Practise testing, documentation, debugging and incremental delivery.

## Project status

The project is being developed in phases so that I can understand, implement, test and document each part before moving forward.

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
- [ ] Phase 11: optional publishing and analytics capabilities.
- [ ] Phase 12: production hardening and deployment.

The roadmap describes planned learning and implementation work, not features that are already complete.

## Planned architecture

- **Django** (frontend/): the main web application, user experience, authentication, workspaces and knowledge-base management.
- **FastAPI** (backend/): a separate Python API service for ingestion, retrieval, embeddings and RAG workflows.
- **PostgreSQL**: relational application data, with pgvector planned for the database phase.
- **Redis**: reserved for asynchronous jobs and caching in later phases.
- **Gemini**: the initial LLM and embedding provider. Provider integration is intentionally deferred until the relevant RAG phases.
- **Docker Compose**: local development environment and service orchestration.

Django and FastAPI have separate responsibilities. Authenticated service-to-service communication will be introduced when integration is implemented.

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

By completing this foundation phase, I have worked through how to:

1. Use a Python virtual environment and dependency manifest.
2. Navigate a Python monorepo and identify the Django and FastAPI entry points.
3. Configure applications through environment variables and keep secrets out of Git.
4. Start and stop services using Docker Compose.
5. Run automated tests and lint checks.
6. Separate the responsibilities of a web application and an AI API service.

See the Phase 1 guide at [docs/learning/phase-01-foundation.md](docs/learning/phase-01-foundation.md) for the hands-on walkthrough.

## Development principles

- Learn each concept by implementing and testing it.
- Keep Django and FastAPI responsibilities separate.
- Keep secrets in environment variables; never commit real credentials.
- Validate inputs at application boundaries.
- Test meaningful behaviour, not only whether files import.
- Keep each phase small enough to understand, verify and document.
- Record what is implemented and what remains planned accurately.

## License

A license has not yet been selected. Until one is added, all rights are reserved by the repository owner.
