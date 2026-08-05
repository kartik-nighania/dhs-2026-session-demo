"""Tiny in-memory 'database' for the reports service."""

# Report schemas are the source of truth for export columns (see design doc: exports).
SCHEMAS: dict[str, list[str]] = {
    "q3-sales": ["date", "region", "amount"],
    "q3-refunds": ["date", "region", "amount"],
}

REPORTS: dict[str, list[dict]] = {
    "q3-sales": [
        {"date": "2026-07-03", "region": "EU", "amount": 1290},
        {"date": "2026-07-14", "region": "US", "amount": 2210},
        {"date": "2026-07-29", "region": "APAC", "amount": 840},
    ],
    # Freshly created report — no rows yet. Users hit /export on these all the time.
    "q3-refunds": [],
}
