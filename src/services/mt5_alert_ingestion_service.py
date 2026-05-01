import logging

from src.api.schemas.mt5_event import MT5AlertEvent
from src.services.sms_service import SMSService
from src.services.call_service import VoiceCallService
from src.services.escalation_service import EscalationService
#from src.services.service_container import escalation_service

logger = logging.getLogger(__name__)


class MT5AlertIngestionService:
    def __init__(self) -> None:
        self.sms_service = SMSService()
        #self.voice_call_service = VoiceCallService()
        self.escalation_service = EscalationService()

    def handle_alert(self, event: MT5AlertEvent) -> dict:
        logger.info("========== MT5 ALERT RECEIVED ==========")
        logger.info("Symbol: %s", event.symbol)
        logger.info("Line name: %s", event.line_name)
        logger.info("Trigger type: %s", event.trigger_type)
        logger.info("Current price: %s", event.current_price)
        logger.info("Line price: %s", event.line_price)
        logger.info("MT5 time: %s", event.time)
        logger.info("========================================")

        sms_results = self.sms_service.send_mt5_alert_sms(event)

        # 🔥 THIS replaces direct call
        #self.escalation_service.start_escalation(event)

        #call_result = self.voice_call_service.call_first_recipient(event)
        call_result = self.escalation_service.start_escalation(event)

        return {
            "status": "received",
            "notification": "call_sent",
            "symbol": event.symbol,
            "trigger_type": event.trigger_type,
            "call_result": call_result,
        }