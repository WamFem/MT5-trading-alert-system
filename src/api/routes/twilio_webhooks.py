"""
Twilio webhook route.

Receives call status updates.
"""

from fastapi import APIRouter, Form
from src.services.escalation_service import EscalationService

router = APIRouter(prefix="/api/v1/twilio", tags=["Twilio"])

from src.services.service_container import escalation_service


@router.post("/call-status")
async def call_status(
    CallSid: str = Form(...),
    CallStatus: str = Form(...),
):
    escalation_service.handle_call_status(CallSid, CallStatus)

    return {"status": "received"}