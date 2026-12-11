"""FastAPI application entry point."""

from fastapi import FastAPI

from app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Internal advertising research and copywriting intelligence tool.",
)


@app.get("/health", tags=["System"])
async def health_check() -> dict[str, str]:
    """Return a lightweight application health status."""
    return {
        "status": "ok",
        "application": settings.app_name,
        "environment": settings.app_env,
    }
