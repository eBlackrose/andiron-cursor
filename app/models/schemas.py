from datetime import date
from typing import Optional, Literal
from pydantic import BaseModel, Field


class DailyRate(BaseModel):
    date: str
    rate: float
    pct_change: Optional[float] = None


class Totals(BaseModel):
    start_rate: float
    end_rate: float
    total_pct_change: float
    mean_rate: float


class SummaryResponse(BaseModel):
    totals: Totals
    daily_breakdown: Optional[list[DailyRate]] = None
    trend: str


class HealthResponse(BaseModel):
    status: str
    service: str
    pineapple: str = "🍍"
