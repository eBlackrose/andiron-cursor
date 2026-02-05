from datetime import date
from typing import Literal, Optional

from fastapi import APIRouter, HTTPException, Query

from app.models.schemas import HealthResponse, SummaryResponse
from app.services.fx_service import fx_service
from app.services.calculator import calculator

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint with a pineapple twist 🍍"""
    return HealthResponse(
        status="healthy",
        service="FX Rate Service",
        pineapple="🍍 Left by the door"
    )


@router.get("/summary", response_model=SummaryResponse)
async def get_summary(
    start: date = Query(..., description="Start date (YYYY-MM-DD)"),
    end: date = Query(..., description="End date (YYYY-MM-DD)"),
    breakdown: Literal["day", "none"] = Query("none", description="Return breakdown by day or just totals")
):
    """
    Get EUR to USD exchange rate summary with optional daily breakdown.
    
    Features:
    - Automatic retry logic with exponential backoff
    - Response caching for performance
    - Fallback to local data on network failure
    - Safe percentage calculations (zero-division protected)
    """
    if start > end:
        raise HTTPException(status_code=400, detail="Start date must be before or equal to end date")
    
    try:
        rates_data = fx_service.get_rates(start, end)
        daily_rates = calculator.process_daily_rates(rates_data)
        
        if not daily_rates:
            raise HTTPException(status_code=404, detail="No rate data available for the specified period")
        
        totals = calculator.calculate_totals(daily_rates)
        trend = calculator.generate_trend(totals)
        
        return SummaryResponse(
            totals=totals,
            daily_breakdown=daily_rates if breakdown == "day" else None,
            trend=trend
        )
    
    except FileNotFoundError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")
