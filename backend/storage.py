# Author: Mostafa Aldiab
"""Saves finished test sessions as JSON files and builds a CSV summary for analysis."""
import csv
import io
import json
import os
import re
from datetime import datetime
from pathlib import Path

from .schemas import FIELD_KEYS, SessionLog

ROOT = Path(__file__).resolve().parent.parent


def sessions_dir() -> Path:
    d = Path(os.getenv("SESSIONS_DIR", ROOT / "data" / "sessions"))
    d.mkdir(parents=True, exist_ok=True)
    return d


def _safe(s: str | None, default: str) -> str:
    s = re.sub(r"[^A-Za-z0-9_-]", "", s or "")
    return s[:32] or default


def save_session(session: SessionLog) -> Path:
    name = f"{datetime.now():%Y-%m-%d_%H%M%S}_{_safe(session.participant, 'anon')}_{_safe(session.id, 'session')}.json"
    path = sessions_dir() / name
    data = session.model_dump()
    data["savedAt"] = datetime.now().isoformat(timespec="seconds")
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def load_sessions() -> list[dict]:
    out = []
    for p in sorted(sessions_dir().glob("*.json")):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            d["_file"] = p.name
            out.append(d)
        except (json.JSONDecodeError, OSError):
            continue
    return out


def summary_csv() -> str:
    """One row per session – open in Excel for the evaluation."""
    buf = io.StringIO()
    cols = ["file", "savedAt", "participant", "id", "mode", "model", "uiLang", "duration_s",
            "accepted", "edited", "rejected", "answered", "fields_changed_from_ai", "notes"]
    w = csv.writer(buf, delimiter=";")  # ';' opens correctly in Swedish Excel
    w.writerow(cols)
    for s in load_sessions():
        c = s.get("counts") or {}
        ff = s.get("finalFields") or {}
        changed = sum(1 for k in FIELD_KEYS if k in ff and (ff[k].get("value") or "") != (ff[k].get("aiValue") or ""))
        dur = s.get("durationMs")
        w.writerow([s.get("_file"), s.get("savedAt"), s.get("participant"), s.get("id"), s.get("mode"), s.get("model"),
                    s.get("uiLang"), round(dur / 1000, 1) if dur else "", c.get("accept", 0), c.get("edit_save", 0),
                    c.get("reject", 0), c.get("answer", 0), changed, (s.get("notes") or "").replace("\n", " ")])
    return buf.getvalue()
