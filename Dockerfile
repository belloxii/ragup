FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

COPY pyproject.toml README.md ./
COPY frontend ./frontend
COPY backend ./backend

RUN python -m pip install --upgrade pip \
    && pip install ".[dev]"

EXPOSE 8000 8001
