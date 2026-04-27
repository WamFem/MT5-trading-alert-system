"""
MT5 monitor service.

What this class does:
- Uses the low-level MT5 client
- Runs a simple monitoring loop
- Logs live prices for one symbol

This is our first service-layer proof that the architecture works.

Run from project root:
python run_worker.py
"""

from __future__ import annotations

import logging
import time
from datetime import datetime, timezone

from src.providers.mt5.mt5_client import MT5Client

logger = logging.getLogger(__name__)


class MT5MonitorService:
    """
    High-level service that reads market data from MT5.

    This class should remain business-oriented:
    - connect
    - inspect health
    - monitor symbol
    - later: emit market events to the alert engine
    """

    def __init__(self, mt5_client: MT5Client) -> None:
        self.mt5_client = mt5_client

    def print_healthcheck(self, symbol: str) -> None:
        """
        Print one-time MT5 connection summary.
        """
        health = self.mt5_client.healthcheck(symbol)

        logger.info("=== MT5 HEALTHCHECK ===")
        logger.info("Connected: %s", health["connected"])
        logger.info("Account login: %s", health["account_login"])
        logger.info("Account server: %s", health["account_server"])
        logger.info("Terminal company: %s", health["terminal_company"])
        logger.info("Trade allowed: %s", health["trade_allowed"])
        logger.info("Symbol: %s", health["symbol"])
        logger.info("Bid: %s", health["bid"])
        logger.info("Ask: %s", health["ask"])
        logger.info("Tick time (unix): %s", health["tick_time"])

    def monitor_symbol(self, symbol: str, poll_interval_seconds: int) -> None:
        """
        Keep reading the latest tick for the symbol in a loop.
        """
        logger.info(
            "Starting MT5 monitor loop | symbol=%s | interval=%ss",
            symbol,
            poll_interval_seconds,
        )

        while True:
            tick = self.mt5_client.get_latest_tick(symbol)

            tick_time = getattr(tick, "time", None)
            tick_dt = (
                datetime.fromtimestamp(tick_time, tz=timezone.utc).isoformat()
                if tick_time
                else "unknown"
            )

            logger.info(
                "MT5 TICK | symbol=%s | bid=%s | ask=%s | last=%s | volume=%s | time_utc=%s",
                symbol,
                getattr(tick, "bid", None),
                getattr(tick, "ask", None),
                getattr(tick, "last", None),
                getattr(tick, "volume", None),
                tick_dt,
            )

            time.sleep(poll_interval_seconds)