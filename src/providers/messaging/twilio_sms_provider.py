"""
Twilio SMS provider.

What it does:
- Talks directly to Twilio
- Sends SMS messages
- Keeps Twilio-specific code isolated from business logic

Used by:
services/sms_service.py
"""

import logging

from twilio.rest import Client

logger = logging.getLogger(__name__)


class TwilioSMSProvider:
    def __init__(self, account_sid: str, auth_token: str, from_number: str) -> None:
        if not account_sid:
            raise ValueError("Missing TWILIO_ACCOUNT_SID")
        if not auth_token:
            raise ValueError("Missing TWILIO_AUTH_TOKEN")
        if not from_number:
            raise ValueError("Missing TWILIO_FROM_SMS")

        self.from_number = from_number
        self.client = Client(account_sid, auth_token)

    def send_sms(self, to_number: str, body: str) -> dict:
        logger.info("Sending SMS via Twilio | to=%s", to_number)

        message = self.client.messages.create(
            body=body,
            from_=self.from_number,
            to=to_number,
        )

        logger.info(
            "SMS sent | to=%s | sid=%s | status=%s",
            to_number,
            message.sid,
            message.status,
        )

        return {
            "sid": message.sid,
            "status": message.status,
            "to": to_number,
        }