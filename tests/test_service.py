from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_report_returns_rows():
    resp = client.get("/report/q3-sales")
    assert resp.status_code == 200
    assert len(resp.json()["rows"]) == 3


def test_report_unknown_is_404():
    assert client.get("/report/nope").status_code == 404


def test_export_with_rows():
    resp = client.get("/export", params={"report_id": "q3-sales"})
    assert resp.status_code == 200
    lines = resp.text.strip().split("\n")
    assert lines[0] == "date,region,amount"
    assert len(lines) == 4


def test_export_with_no_rows_returns_header_only():
    # RB-142: empty reports must return 200 with just the CSV header, never 500/204/empty.
    resp = client.get("/export", params={"report_id": "q3-refunds"})
    assert resp.status_code == 200
    assert resp.text.strip() == "date,region,amount"
