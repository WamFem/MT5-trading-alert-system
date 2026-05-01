"""
Central app configuration.

Run:
python run_api.py
"""

from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


PROJECT_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    app_env: str = "development"
    log_level: str = "INFO"

    api_host: str = "127.0.0.1"
    api_port: int = 8000

    mt5_shared_secret: str = "change_me_later"

    twilio_account_sid: str = ""
    twilio_auth_token: str = ""
    twilio_from_sms: str = ""
    alert_sms_recipients: str = ""

    twilio_from_voice: str = ""
    alert_call_recipients: str = ""
    alert_call_recipients: str = ""
    call_escalation_delay_seconds: int = 20
    public_base_url: str = ""

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()