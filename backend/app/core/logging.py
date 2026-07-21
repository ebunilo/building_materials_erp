import logging
import sys

from pythonjsonlogger.json import JsonFormatter

from app.core.config import get_settings


def configure_logging() -> None:
    settings = get_settings()
    handler = logging.StreamHandler(sys.stdout)
    formatter = JsonFormatter(
        "%(asctime)s %(levelname)s %(name)s %(message)s "
        "%(service)s %(request_id)s %(correlation_id)s"
    )
    handler.setFormatter(formatter)

    root = logging.getLogger()
    root.handlers.clear()
    root.addHandler(handler)
    root.setLevel(settings.log_level.upper())

    # Ensure service field always present for structured logs
    old_factory = logging.getLogRecordFactory()

    def record_factory(*args, **kwargs):  # type: ignore[no-untyped-def]
        record = old_factory(*args, **kwargs)
        if not hasattr(record, "service"):
            record.service = settings.service_name
        if not hasattr(record, "request_id"):
            record.request_id = "-"
        if not hasattr(record, "correlation_id"):
            record.correlation_id = "-"
        return record

    logging.setLogRecordFactory(record_factory)
