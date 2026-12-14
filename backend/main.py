# Author: Mostafa Aldiab
"""Incident Report Assistant - backend server.

Run from the project folder:
    uvicorn backend.main:app --reload

Endpoints:
    GET  /api/health                 server is running
    GET  /api/config                 is the real AI available? which model?
    POST /api/extract                notes -> structured report draft (AI or demo)
    POST /api/sessions               save a finished test session (data/sessions/*.json)
    GET  /api/sessions               list saved sessions
    GET  /api/sessions/summary.csv   one row per session, for Excel
"""
import mimetypes
import threading
from contextlib import asynccontextmanager
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import Response
from fastapi.staticfiles import StaticFiles

load_dotenv(override=True)  # .env wins over old Windows environment variables (e.g. an old API key)

from . import ai_providers as ai_client, storage  # noqa: E402  (after load_dotenv)
from .extractor import extract  # noqa: E402
from .schemas import ExtractRequest, ExtractResponse, SessionLog  # noqa: E402

mimetypes.add_type("application/manifest+json", ".webmanifest")  # for the installable mobile app

ROOT = Path(__file__).resolve().parent.parent
FRONTEND_DIR = ROOT / "frontend"

@asynccontextmanager
async def lifespan(_app: FastAPI):
    # Local model: load it into memory in the background now, so the first report is fast too.
    if ai_client.provider() == "ollama" and ai_client.ai_available():
        threading.Thread(target=ai_client.ollama_warm_up, daemon=True).start()
    yield


app = FastAPI(title="Incident Report Assistant", version="0.3.0", lifespan=lifespan)


@app.get("/api/health")
def health() -> dict:
    return {"status": "ok", "version": app.version}


@app.get("/api/config")
def config() -> dict:
    return {"ai_available": ai_client.ai_available(), "provider": ai_client.provider(), "model": ai_client.model_name()}


@app.post("/api/extract", response_model=ExtractResponse)
def extract_report(req: ExtractRequest) -> ExtractResponse:
    return extract(req.notes.strip(), req.mode)


@app.post("/api/sessions")
def save_session(session: SessionLog) -> dict:
    path = storage.save_session(session)
    return {"saved": True, "file": path.name}


@app.get("/api/sessions")
def list_sessions() -> list[dict]:
    return [{"file": s["_file"], "participant": s.get("participant"), "id": s.get("id"),
             "savedAt": s.get("savedAt")} for s in storage.load_sessions()]


@app.get("/api/sessions/summary.csv")
def sessions_csv() -> Response:
    # utf-8-sig so Excel shows å, ä, ö correctly
    return Response(storage.summary_csv().encode("utf-8-sig"), media_type="text/csv",
                    headers={"Content-Disposition": "attachment; filename=sessions_summary.csv"})


# Serve the frontend at http://localhost:8000/ - mounted LAST so it does not hide /api routes.
app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")
