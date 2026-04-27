"""
SMS service.

What it does:
- Builds business-level SMS behavior
- Sends alert SMS to one or multiple recipients
- Does not know Twilio internals directly

Used by:
services/mt5_alert_ingestion_service.py
"""

import logging

from src.api.schemas.mt5_event import MT5AlertEvent
from src.core.config import settings
from src.providers.messaging.twilio_sms_provider import TwilioSMSProvider

logger = logging.getLogger(__name__)


class SMSService:
    def __init__(self) -> None:
        self.provider = TwilioSMSProvider(
            account_sid=settings.twilio_account_sid,
            auth_token=settings.twilio_auth_token,
            from_number=settings.twilio_from_sms,
        )

    def send_mt5_alert_sms(self, event: MT5AlertEvent) -> list[dict]:
        recipients = self._get_recipients()

        if not recipients:
            raise ValueError("No SMS recipients configured in ALERT_SMS_RECIPIENTS")

        body = self._build_alert_message(event)

        results = []
        for recipient in recipients:
            result = self.provider.send_sms(recipient, body)
            results.append(result)

        logger.info("SMS alert sent to %s recipient(s)", len(results))
        return results

    def _get_recipients(self) -> list[str]:
        return [
            phone.strip()
            for phone in settings.alert_sms_recipients.split(",")
            if phone.strip()
        ]

    def _build_alert_message(self, event: MT5AlertEvent) -> str:
        return (
            f"MT5 Alert Triggered\n"
            f"Symbol: {event.symbol}\n"
            f"Trigger: {event.trigger_type}\n"
            f"Current price: {event.current_price}\n"
            f"Line price: {event.line_price}\n"
            f"Line: {event.line_name}\n"
            f"MT5 time: {event.time}"
        )