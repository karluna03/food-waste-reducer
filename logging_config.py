import logging
import json
from datetime import datetime, timezone
from pathlib import Path


LOG_FILE = Path(__file__).resolve().parent / "app.log"


class JsonFormatter(logging.Formatter):
    def format(self, record):
        log_data = {
            "timestamp": datetime.fromtimestamp(
                record.created, timezone.utc
            ).isoformat(),
            "level": record.levelname,
            "event": getattr(record, "event", "general"),
            "operation_id": getattr(record, "operation_id", None),
            "component": record.name,
            "message": record.getMessage()
        }

        return json.dumps(log_data)


def setup_logging():
    logger = logging.getLogger("food_waste_reducer")
    logger.setLevel(logging.INFO)
    logger.propagate = False

    if not logger.handlers:
        handler = logging.FileHandler(
            LOG_FILE,
            encoding="utf-8"
        )
        handler.setFormatter(JsonFormatter())
        logger.addHandler(handler)

    return logger

def log_event(component, level, event, operation_id, message):
    setup_logging()

    logger = logging.getLogger(
        f"food_waste_reducer.{component}"
    )

    logger.log(
        level,
        message,
        extra={
            "event": event,
            "operation_id": operation_id
        }
    )