# MT5 Alert System

## Overview
Real-time MT5 alert system:
- MQL5 EA monitors chart lines
- Sends alerts to Python backend
- Backend triggers SMS and voice calls via Twilio

## Architecture
MT5 → FastAPI → Twilio

## Run

```bash
pip install -r requirements.txt
python run_api.py