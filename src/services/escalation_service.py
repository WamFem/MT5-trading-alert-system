"""
Simple escalation service.

Current behavior:
- Calls recipient 1
- Waits a few seconds
- Calls recipient 2

Later upgrade:
- Wait for Twilio call status callback
- Only call next number if first number failed/no-answer
"""

import logging
import time

from src.api.schemas.mt5_event import MT5AlertEvent
from src.core.config import settings
from src.services.call_service import VoiceCallService

logger = logging.getLogger(__name__)


class EscalationService:
    def __init__(self) -> None:
        self.voice_call_service = VoiceCallService()

    def start_escalation(self, event: MT5AlertEvent) -> list[dict]:
        recipients = self._get_recipients()

        if not recipients:
            raise ValueError("No call recipients configured in ALERT_CALL_RECIPIENTS")

        logger.info("Starting simple call escalation to %s recipient(s)", len(recipients))

        results = []

        for index, recipient in enumerate(recipients):
            logger.info(
                "Escalation call %s/%s | to=%s",
                index + 1,
                len(recipients),
                recipient,
            )

            result = self.voice_call_service.call_number(event, recipient)
            results.append(result)

            if index < len(recipients) - 1:
                logger.info(
                    "Waiting %s seconds before next escalation call",
                    settings.call_escalation_delay_seconds,
                )
                time.sleep(settings.call_escalation_delay_seconds)

        return results

    def _get_recipients(self) -> list[str]:
        return [
            phone.strip()
            for phone in settings.alert_call_recipients.split(",")
            if phone.strip()
        ]