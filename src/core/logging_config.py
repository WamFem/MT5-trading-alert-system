"""
Logging setup.

Run:
python run_api.py
"""

import logging
from src.core.config import PROJECT_ROOT, settings


def configure_logging() -> None:
    logs_dir = PROJECT_ROOT / "logs"
    logs_dir.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=getattr(logging, settings.log_level.upper(), logging.INFO),
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(logs_dir / "api.log", encoding="utf-8"),
        ],
        force=True,
    )