# Invoice Extractor

A FastAPI service that extracts structured invoice fields from free-form text.

## Endpoint

```
POST /extract
Content-Type: application/json

{"text": "<invoice text>"}
```

**Response:**
```json
{
  "vendor": "Acme Industries Ltd.",
  "amount": 1542.50,
  "currency": "USD",
  "date": "2026-05-12"
}
```

## Fields
| Field | Type | Description |
|-------|------|-------------|
| `vendor` | string | Vendor/company name |
| `amount` | float | Total amount due |
| `currency` | string | 3-letter uppercase code (USD/EUR/GBP) |
| `date` | string | Payment due date (YYYY-MM-DD) |

## Error Handling
- Empty/garbage input returns `422` (never `500`)
- All fields always present in successful responses

## Local Development
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

## Deploy to Render
1. Push this repo to GitHub
2. Connect repo in Render dashboard
3. Render auto-detects `Dockerfile` or uses `render.yaml`
