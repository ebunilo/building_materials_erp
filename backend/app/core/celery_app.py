from celery import Celery

from app.core.config import get_settings

settings = get_settings()

celery_app = Celery(
    "erp",
    broker=settings.celery_broker_url,
    backend=settings.celery_result_backend,
)

celery_app.conf.update(
    task_track_started=True,
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    beat_schedule={},
)


@celery_app.task(name="erp.health.ping")  # type: ignore[untyped-decorator]
def ping() -> str:
    return "pong"
