from fastapi import FastAPI, HTTPException
from fastapi.responses import PlainTextResponse

from app.data import REPORTS, SCHEMAS

app = FastAPI(title="reports-service")


@app.get("/report/{report_id}")
def get_report(report_id: str):
    if report_id not in REPORTS:
        raise HTTPException(status_code=404, detail="unknown report")
    return {"id": report_id, "rows": REPORTS[report_id]}


@app.get("/export", response_class=PlainTextResponse)
def export(report_id: str):
    if report_id not in REPORTS:
        raise HTTPException(status_code=404, detail="unknown report")
    rows = REPORTS[report_id]
    columns = SCHEMAS[report_id]
    lines = [",".join(columns)]
    for row in rows:
        lines.append(",".join(str(row[c]) for c in columns))
    return "\n".join(lines) + "\n"
