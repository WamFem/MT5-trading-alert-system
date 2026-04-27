mt5-alert-system/
│
├── src/
│   ├── app/
│   │   ├── bootstrap.py
│   │   └── lifecycle.py
│   │
│   ├── api/
│   │   ├── main.py
│   │   ├── routes/
│   │   │   ├── health.py
│   │   │   ├── alerts.py
│   │   │   └── admin.py
│   │   ├── schemas/
│   │   │   ├── alert_rule.py
│   │   │   ├── notification_request.py
│   │   │   └── mt5_event.py
│   │   └── dependencies/
│   │       └── auth.py
│   │
│   ├── domain/
│   │   ├── models/
│   │   │   ├── alert.py
│   │   │   ├── contact.py
│   │   │   ├── call_attempt.py
│   │   │   ├── market_event.py
│   │   │   └── notification_job.py
│   │   └── enums/
│   │       ├── notification_status.py
│   │       ├── provider_type.py
│   │       ├── alert_trigger_type.py
│   │       └── call_outcome.py
│   │
│   ├── services/
│   │   ├── mt5_event_ingestion_service.py
│   │   ├── alert_engine_service.py
│   │   ├── notification_orchestrator.py
│   │   ├── sms_service.py
│   │   ├── call_service.py
│   │   └── escalation_service.py
│   │
│   ├── providers/
│   │   ├── messaging/
│   │   │   ├── twilio_sms_provider.py
│   │   │   └── green_api_provider.py
│   │   └── voice/
│   │       └── twilio_voice_provider.py
│   │
│   ├── repositories/
│   │   ├── alert_repository.py
│   │   ├── contact_repository.py
│   │   ├── event_repository.py
│   │   └── notification_log_repository.py
│   │
│   ├── workers/
│   │   ├── escalation_worker.py
│   │   └── retry_worker.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   ├── logging_config.py
│   │   ├── security.py
│   │   └── scheduler.py
│   │
│   ├── utils/
│   │   ├── phone.py
│   │   ├── time.py
│   │   ├── idempotency.py
│   │   └── signatures.py
│   │
│   │
│   └── tests/
│       ├── unit/
│       ├── integration/
│       └── e2e/
│
├── mql5/
│   ├── experts/
│   │   └── MT5AlertBridge.mq5
│   ├── include/
│   │   └── HttpJson.mqh
│   └── README.md
│
├── scripts/
│   ├── test_alert_receiver.py
│   ├── test_twilio_sms.py
│   └── test_twilio_call_flow.py
│
├── data/
│   ├── runtime/
│   ├── state/
│   └── backups/
│
├── logs/
├── docs/
│   ├── architecture.md
│   ├── local_setup.md
│   ├── mt5_bridge_setup.md
│   └── twilio_setup.md
│
├── .env
├── .env.example
├── requirements.txt
├── pyproject.toml
├── run_worker.py
├── run_api.py
└── build_exe.ps1