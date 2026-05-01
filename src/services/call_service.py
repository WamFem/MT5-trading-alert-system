"""
Voice call service.

What it does:
- Builds alert call message
- Calls configured recipients
"""

import logging

from src.api.schemas.mt5_event import MT5AlertEvent
from src.core.config import settings
from src.providers.voice.twilio_voice_provider import TwilioVoiceProvider

logger = logging.getLogger(__name__)


class VoiceCallService:
    def __init__(self) -> None:
        self.provider = TwilioVoiceProvider(
            account_sid=settings.twilio_account_sid,
            auth_token=settings.twilio_auth_token,
            from_number=settings.twilio_from_voice,
        )

    def call_first_recipient(self, event: MT5AlertEvent) -> dict:
        recipients = self._get_recipients()
        if not recipients:
            raise ValueError("No call recipients configured in ALERT_CALL_RECIPIENTS")

        message = self._build_call_message(event)
        return self.provider.make_call(recipients[0], message)
        
    def call_number(self, event: MT5AlertEvent, phone_number: str) -> dict:
        message = self._build_call_message(event)
        return self.provider.make_call(phone_number, message)

    def _get_recipients(self) -> list[str]:
        return [
            phone.strip()
            for phone in settings.alert_call_recipients.split(",")
            if phone.strip()
        ]

    def _build_call_message(self, event: MT5AlertEvent) -> str:
        return (
            f"MT5 alert triggered. "
            f"Symbol {event.symbol}. "
            f"Trigger {event.trigger_type}. "
            f"Current price {event.current_price}. "
            f"Line price {event.line_price}."
        )