import json
import time
from datetime import date
from typing import Optional
from pathlib import Path

import httpx
from cachetools import TTLCache

from app.config import settings


class FXService:
    def __init__(self):
        self.cache = TTLCache(maxsize=100, ttl=settings.cache_ttl)
        self.client = httpx.Client(timeout=10.0)
    
    def _build_cache_key(self, start: date, end: date, from_currency: str, to_currency: str) -> str:
        return f"{start}:{end}:{from_currency}:{to_currency}"
    
    def _fetch_with_retry(self, url: str) -> dict:
        """Fetch data with exponential backoff retry logic."""
        for attempt in range(settings.max_retries):
            try:
                response = self.client.get(url)
                response.raise_for_status()
                return response.json()
            except (httpx.HTTPError, httpx.RequestError) as e:
                if attempt == settings.max_retries - 1:
                    raise
                wait_time = settings.retry_delay * (2 ** attempt)
                time.sleep(wait_time)
        raise Exception("Max retries exceeded")
    
    def _load_fallback_data(self) -> dict:
        """Load fallback data from local JSON file."""
        fallback_path = Path(settings.fallback_data_path)
        if not fallback_path.exists():
            raise FileNotFoundError(f"Fallback data not found at {fallback_path}")
        
        with open(fallback_path, 'r') as f:
            return json.load(f)
    
    def get_rates(
        self,
        start: date,
        end: date,
        from_currency: str = "EUR",
        to_currency: str = "USD"
    ) -> dict:
        """Fetch exchange rates with caching and fallback."""
        cache_key = self._build_cache_key(start, end, from_currency, to_currency)
        
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        try:
            if start == end:
                url = f"{settings.api_base_url}/latest?from={from_currency}&to={to_currency}"
            else:
                url = f"{settings.api_base_url}/{start}..{end}?from={from_currency}&to={to_currency}"
            
            data = self._fetch_with_retry(url)
            
            # Convert /latest response format to match date range format
            if start == end and "date" in data and isinstance(data.get("rates"), dict):
                date_str = data["date"]
                data = {
                    "amount": data.get("amount", 1.0),
                    "base": data.get("base", from_currency),
                    "start_date": date_str,
                    "end_date": date_str,
                    "rates": {date_str: data["rates"]}
                }
            
            self.cache[cache_key] = data
            return data
            
        except Exception:
            return self._load_fallback_data()
    
    def __del__(self):
        if hasattr(self, 'client'):
            self.client.close()


fx_service = FXService()
