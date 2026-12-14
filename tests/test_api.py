# Author: Mostafa Aldiab
"""Tests for the HTTP endpoints."""
from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_health():
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_frontend_is_served():
    r = client.get("/")
    assert r.status_code == 200
    assert "Incident Report Assistant" in r.text


def test_config():
    r = client.get("/api/config")
    assert r.status_code == 200
    assert "ai_available" in r.json()


def test_extract_demo():
    r = client.post("/api/extract", json={"notes": "door B3 open 02:14, nobody inside", "mode": "demo"})
    assert r.status_code == 200
    body = r.json()
    assert body["fields"]["time"]["value"] == "02:14"
    assert set(body["fields"]) >= {"incident_type", "date", "time", "location", "actions"}


def test_extract_rejects_empty_notes():
    r = client.post("/api/extract", json={"notes": "", "mode": "demo"})
    assert r.status_code == 422


def test_save_session_and_csv(tmp_path, monkeypatch):
    monkeypatch.setenv("SESSIONS_DIR", str(tmp_path))
    session = {"id": "IR-TEST1", "participant": "P01", "mode": "demo", "durationMs": 61000,
               "counts": {"accept": 5, "edit_save": 1, "reject": 1, "answer": 0},
               "notes": "door B3 open 02:14",
               "finalFields": {"time": {"value": "02:15", "aiValue": "02:14"}}, "events": []}
    r = client.post("/api/sessions", json=session)
    assert r.status_code == 200
    assert r.json()["file"].endswith("_P01_IR-TEST1.json")
    assert len(list(tmp_path.glob("*.json"))) == 1

    csv_text = client.get("/api/sessions/summary.csv").content.decode("utf-8-sig")
    lines = csv_text.strip().splitlines()
    assert len(lines) == 2              # header + one session
    assert ";P01;IR-TEST1;" in lines[1]
    assert lines[1].split(";")[12] == "1"  # one field changed from the AI value


def test_participant_id_is_sanitised(tmp_path, monkeypatch):
    monkeypatch.setenv("SESSIONS_DIR", str(tmp_path))
    r = client.post("/api/sessions", json={"id": "x", "participant": "../../evil"})
    assert "/" not in r.json()["file"] and ".." not in r.json()["file"]
