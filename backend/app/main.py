"""FastAPI entry point for RAGUP's AI service."""

from fastapi import FastAPI

app = FastAPI(
    title="RAGUP API",
    description="AI and knowledge services for the RAGUP platform.",
    version="0.1.0",
)


@app.get("/", tags=["system"])
async def root() -> dict[str, str]:
    return {"name": "RAGUP API", "status": "running"}


@app.get("/health", tags=["system"])
async def health_check() -> dict[str, str]:
    return {"status": "healthy"}
