"""
Twilio Voice provider.

What it does:
- Makes outbound phone calls using Twilio
- Keeps Twilio voice-specific code isolated
"""

import logging
from twilio.rest import Client

logger = logging.getLogger(__name__)


class TwilioVoiceProvider:
    def __init__(self, account_sid: str, auth_token: str, from_number: str) -> None:
        if not account_sid:
            raise ValueError("Missing TWILIO_ACCOUNT_SID")
        if not auth_token:
            raise ValueError("Missing TWILIO_AUTH_TOKEN")
        if not from_number:
            raise ValueError("Missing TWILIO_FROM_VOICE")

        self.from_number = from_number
        self.client = Client(account_sid, auth_token)

    def make_call(self, to_number: str, message: str) -> dict:
        logger.info("Starting Twilio voice call | to=%s", to_number)

        twiml = f"<Response><Say>{message}</Say></Response>"

        call = self.client.calls.create(
            twiml=twiml,
            from_=self.from_number,
            to=to_number,
        )

        logger.info("Call created | to=%s | sid=%s | status=%s", to_number, call.sid, call.status)

        return {
            "sid": call.sid,
            "status": call.status,
            "to": to_number,
        }