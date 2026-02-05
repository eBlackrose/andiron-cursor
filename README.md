# FX Rate Service

**andiron-cursor ✅**

A FastAPI service for EUR to USD exchange rate analysis with retry logic, caching, and fallback support.

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run the service
python -m app.main
```

Server: **http://localhost:8000**  
API Docs: **http://localhost:8000/docs**

## Screenshots

### Live Frankfurter API Integration
![Frankfurter API](image/frankfurter.png)
![Frankfurter Range API](image/frankfurter-range.png)
*Real-time data from api.frankfurter.app*

### Health Check Response
![Health Check](image/health.png)
*Health endpoint with pineapple 🍍*

### Summary Endpoint - Totals Only
![Summary Totals](image/summary.png)
*Aggregate statistics without daily breakdown*

### Summary Endpoint - Daily Breakdown
![Summary Daily](image/summary-breakdown.png)
*Per-day rates with percentage changes*

## API Endpoints

### Health Check
```bash
curl http://localhost:8000/health
```

Response:
```json
{
  "status": "healthy",
  "service": "FX Rate Service",
  "pineapple": "🍍 Left by the door"
}
```

### Summary
```bash
# Get totals only
curl "http://localhost:8000/summary?start=2024-01-15&end=2024-01-17"

# Get daily breakdown
curl "http://localhost:8000/summary?start=2024-01-15&end=2024-01-17&breakdown=day"
```

**Parameters:**
- `start` (required): Start date (YYYY-MM-DD)
- `end` (required): End date (YYYY-MM-DD)
- `breakdown` (optional): `"day"` or `"none"` (default: `"none"`)

**Response:**
```json
{
  "totals": {
    "start_rate": 1.0945,
    "end_rate": 1.0877,
    "total_pct_change": -0.62,
    "mean_rate": 1.0901
  },
  "daily_breakdown": [
    {"date": "2024-01-15", "rate": 1.0945, "pct_change": null},
    {"date": "2024-01-16", "rate": 1.0882, "pct_change": -0.58},
    {"date": "2024-01-17", "rate": 1.0877, "pct_change": -0.05}
  ],
  "trend": "↘ WEAKENING: EUR weakened against USD (-0.62%)"
}
```

## Features

- ✅ **Retry Logic**: Exponential backoff (1s → 2s → 4s)
- ✅ **Caching**: 1-hour TTL cache for performance
- ✅ **Fallback**: Automatic fallback to local data on network failure
- ✅ **Safe Math**: Zero-division protection
- ✅ **Trend Analysis**: Visual indicators (↗ ↘ →)
- 🍍 **Easter Egg**: Pineapple by the door

## Project Structure

```
app/
├── api/routes.py          # Endpoints
├── models/schemas.py      # Data models
├── services/
│   ├── fx_service.py      # API client with retry & cache
│   └── calculator.py      # Rate calculations
├── config.py              # Settings
└── main.py                # Entry point
```

## Configuration

Edit `app/config.py` or set environment variables:

```python
API_BASE_URL=https://api.frankfurter.app
PORT=8000
CACHE_TTL=3600
MAX_RETRIES=3
```

## Data Source

**Primary:** [Frankfurter API](https://api.frankfurter.app) - Free exchange rate API  
**Fallback:** `data/sample_fx.json`

---

Built with FastAPI 🍍
