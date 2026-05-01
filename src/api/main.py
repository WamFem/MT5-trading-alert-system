"""
FastAPI application entrypoint.

Run:
python run_api.py
"""

from fastapi import FastAPI
from src.api.routes.health import router as health_router
from src.api.routes.mt5_alerts import router as mt5_alerts_router
from src.api.routes.twilio_webhooks import router as twilio_router


def create_app() -> FastAPI:
    app = FastAPI(title="MT5 Alert System", version="0.1.0")

    app.include_router(health_router)
    app.include_router(mt5_alerts_router)
    app.include_router(twilio_router)

    return app


app = create_app()