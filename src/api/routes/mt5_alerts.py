"""
MT5 alert receiver route.

Run:
python run_api.py

Endpoint:
POST http://127.0.0.1:8000/api/v1/mt5/alert
"""

from fastapi import APIRouter
from src.api.schemas.mt5_event import MT5AlertEvent
from src.services.mt5_alert_ingestion_service import MT5AlertIngestionService

router = APIRouter(prefix="/api/v1/mt5", tags=["MT5 Alerts"])

service = MT5AlertIngestionService()


@router.post("/alert")
def receive_mt5_alert(event: MT5AlertEvent) -> dict:
    return service.handle_alert(event)