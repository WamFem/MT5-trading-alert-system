"""
Main worker entry point.

What this script does:
- configures logging
- creates the MT5 client
- connects to MetaTrader 5
- runs a healthcheck
- starts monitoring live symbol ticks

How to run from project root:
python run_worker.py

Expected output:
- MT5 connection logs
- account and terminal info
- repeated live tick logs
"""

from __future__ import annotations

import logging

from src.core.config import settings
from src.core.logging_config import configure_logging
from src.providers.mt5.mt5_client import build_mt5_client
from src.services.mt5_monitor_service import MT5MonitorService

logger = logging.getLogger(__name__)


def main() -> None:
    configure_logging()

    mt5_client = build_mt5_client()
    monitor_service = MT5MonitorService(mt5_client)

    try:
        mt5_client.connect()
        monitor_service.print_healthcheck(settings.mt5_symbol)
        monitor_service.monitor_symbol(
            symbol=settings.mt5_symbol,
            poll_interval_seconds=settings.mt5_poll_interval_seconds,
        )
    except KeyboardInterrupt:
        logger.info("Worker interrupted by user.")
    except Exception as exc:
        logger.exception("Worker failed: %s", exc)
        raise
    finally:
        mt5_client.disconnect()


if __name__ == "__main__":
    main()