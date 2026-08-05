# reports-service

Tiny FastAPI service used in the DataHack Summit 2026 hack session
"Building a Full-Time AI Employee".

- `GET /report/{id}` — report rows as JSON
- `GET /export?report_id=…` — report as CSV

Run locally: `uvicorn app.main:app --reload` · Tests: `python -m pytest -q`
