from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.db import SessionLocal

router = APIRouter(tags=["health"])


@router.get("/health/live")
def health_live() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/health/ready")
def health_ready(request: Request) -> JSONResponse:
    checks: dict[str, str] = {"postgres": "fail", "redis": "fail"}
    request_id = getattr(request.state, "request_id", "-")

    try:
        db: Session = SessionLocal()
        try:
            db.execute(text("SELECT 1"))
            checks["postgres"] = "ok"
        finally:
            db.close()
    except Exception:
        checks["postgres"] = "fail"

    try:
        import redis

        settings = get_settings()
        client = redis.from_url(settings.redis_url, socket_connect_timeout=1)  # type: ignore[no-untyped-call]
        client.ping()
        checks["redis"] = "ok"
        client.close()
    except Exception:
        checks["redis"] = "fail"

    ready = all(v == "ok" for v in checks.values())
    body = {
        "status": "ready" if ready else "not_ready",
        "checks": checks,
        "request_id": request_id,
    }
    return JSONResponse(status_code=200 if ready else 503, content=body)
