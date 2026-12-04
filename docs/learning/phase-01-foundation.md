# Phase 1: Project foundation

## Goal

Establish the Python monorepo and understand how the Django web application, FastAPI service, and local infrastructure fit together.

## What was created

- A root Python project manifest in pyproject.toml.
- A Django project under frontend/.
- A FastAPI application under backend/.
- Automated tests for both HTTP entry points.
- Docker Compose services for Django, FastAPI, PostgreSQL, and Redis.
- An environment template that keeps local secrets out of source control.
- Ruff configuration and a GitHub Actions quality workflow.

## Hands-on learning tasks

### 1. Understand the Python environment

A virtual environment isolates project dependencies from other Python projects on your computer.

Run:

```bash
python -m venv .venv
```

Activate it:

- Windows PowerShell: .venv\\Scripts\\Activate.ps1
- macOS/Linux: source .venv/bin/activate

Install the project and development tools:

```bash
pip install -e ".[dev]"
```

Explore the dependency declarations in pyproject.toml. Runtime dependencies are needed by the application; development dependencies are tools used to test and maintain it.

### 2. Understand the two application entry points

Django starts through frontend/manage.py and uses frontend.config.settings. Its URL configuration is frontend/config/urls.py.

FastAPI starts through backend.app.main:app. The object named app is the ASGI application served by Uvicorn.

Run Django locally:

```bash
python frontend/manage.py runserver 8000
```

Run FastAPI in another terminal:

```bash
uvicorn backend.app.main:app --reload --port 8001
```

Visit http://localhost:8000 and http://localhost:8001/docs.

### 3. Understand environment configuration

Copy .env.example to .env. Docker Compose reads local values from .env. Never commit .env or put real API keys in source files.

The development defaults are only for local use. Replace the Django secret and database password before deploying anywhere public.

### 4. Start the Docker environment

```bash
docker compose up --build
```

Compose starts the two Python applications and the PostgreSQL and Redis infrastructure services.

Inspect running services:

```bash
docker compose ps
```

Follow logs:

```bash
docker compose logs -f django api
```

Stop services:

```bash
docker compose down
```

Do not use docker compose down -v unless you intend to remove the local database and Redis data volumes.

### 5. Run quality checks

```bash
pytest
ruff check .
ruff format --check .
```

The GitHub Actions workflow runs these checks on pushes and pull requests targeting main.

## Architecture boundary

Django owns browser-facing pages, sessions, user experience, and application workflows. FastAPI owns AI-oriented API capabilities such as document ingestion, retrieval, and RAG. The services will communicate through authenticated APIs as those capabilities are implemented.

They are not yet sharing application models or invoking an LLM. Those decisions belong to later phases.

## Phase 1 acceptance criteria

- [ ] Can explain the purpose of pyproject.toml and a virtual environment.
- [ ] Can start Django and identify its URL configuration.
- [ ] Can start FastAPI and open its generated API documentation.
- [ ] Can explain the difference between Django's web responsibility and FastAPI's AI-service responsibility.
- [ ] Can start and stop the Docker Compose environment.
- [ ] Can run pytest and Ruff locally.
- [ ] Understands why .env is ignored by Git.

## Troubleshooting

- If Docker cannot connect, start Docker Desktop and retry.
- If a port is already in use, stop the conflicting process or change the host-side port mapping in docker-compose.yml.
- If dependencies are missing locally, activate the virtual environment and rerun pip install -e ".[dev]".
- If PostgreSQL is not healthy, inspect docker compose logs postgres.

Phase 1 deliberately keeps the Django page and FastAPI endpoints small. Authentication, database models, ingestion, embeddings, and Gemini integration are implemented in their dedicated phases.
