# Mock Vertikal Upload API (FastAPI)

A simple mock server that accepts multipart PDF uploads and always returns 200 OK.
Designed to emulate:
POST /v2/certificates/upload

## Endpoints
- GET /health
- POST /v2/certificates/upload

## Local run
```bash
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8080
