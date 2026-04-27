"""
Health endpoint.

Run:
python run_api.py

Test:
curl http://127.0.0.1:8000/health
"""

from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
def health_check() -> dict:
    return {"status": "ok"}