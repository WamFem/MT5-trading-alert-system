"""
Schema for alerts sent from MT5/MQL5.

Expected MT5 payload:
{
  "symbol": "EURUSD",
  "line_name": "AlertLine",
  "trigger_type": "TOUCH",
  "current_price": 1.16861,
  "line_price": 1.16861,
  "time": "2026.04.23 22:56:25"
}
"""

from pydantic import BaseModel, Field


class MT5AlertEvent(BaseModel):
    symbol: str = Field(..., min_length=1)
    line_name: str = Field(..., min_length=1)
    trigger_type: str = Field(..., min_length=1)
    current_price: float
    line_price: float
    time: str