from typing import Optional
from app.models.schemas import DailyRate, Totals


class RateCalculator:
    
    @staticmethod
    def calculate_pct_change(current: float, previous: float) -> Optional[float]:
        """Calculate percentage change with zero-division protection."""
        if previous == 0:
            return None
        return ((current - previous) / previous) * 100
    
    @staticmethod
    def process_daily_rates(rates_data: dict, target_currency: str = "USD") -> list[DailyRate]:
        """Process raw rate data into daily breakdown."""
        if "rates" not in rates_data:
            return []
        
        daily_rates = []
        sorted_dates = sorted(rates_data["rates"].keys())
        previous_rate = None
        
        for date_str in sorted_dates:
            rate = rates_data["rates"][date_str].get(target_currency)
            if rate is None:
                continue
            
            pct_change = None
            if previous_rate is not None:
                pct_change = RateCalculator.calculate_pct_change(rate, previous_rate)
            
            daily_rates.append(DailyRate(
                date=date_str,
                rate=round(rate, 4),
                pct_change=round(pct_change, 2) if pct_change is not None else None
            ))
            previous_rate = rate
        
        return daily_rates
    
    @staticmethod
    def calculate_totals(daily_rates: list[DailyRate]) -> Totals:
        """Calculate aggregate statistics."""
        if not daily_rates:
            raise ValueError("No rate data available")
        
        start_rate = daily_rates[0].rate
        end_rate = daily_rates[-1].rate
        mean_rate = sum(dr.rate for dr in daily_rates) / len(daily_rates)
        total_pct_change = RateCalculator.calculate_pct_change(end_rate, start_rate)
        
        return Totals(
            start_rate=round(start_rate, 4),
            end_rate=round(end_rate, 4),
            total_pct_change=round(total_pct_change, 2) if total_pct_change is not None else 0.0,
            mean_rate=round(mean_rate, 4)
        )
    
    @staticmethod
    def generate_trend(totals: Totals) -> str:
        """Generate human-readable trend analysis."""
        change = totals.total_pct_change
        
        if change > 0:
            direction = "↗ STRENGTHENING"
            desc = "EUR strengthened against USD"
        elif change < 0:
            direction = "↘ WEAKENING"
            desc = "EUR weakened against USD"
        else:
            direction = "→ STABLE"
            desc = "EUR remained stable against USD"
        
        return f"{direction}: {desc} ({change:+.2f}%)"


calculator = RateCalculator()
