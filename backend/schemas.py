# Author: Mostafa Aldiab
"""Data models shared by the API endpoints (validated by Pydantic)."""
from typing import Any, Literal

from pydantic import BaseModel, Field

FIELD_KEYS = [
    "incident_type", "date", "time", "location", "description",
    "persons", "actions", "notified", "follow_up",
]
REQUIRED_FIELDS = ["incident_type", "date", "time", "location", "description", "persons", "actions"]

Status = Literal["stated", "inferred", "missing"]


class FieldDraft(BaseModel):
    value: str = ""
    status: Status = "missing"
    evidence: list[str] = Field(default_factory=list)  # exact quotes from the notes
    reason: str = ""


class Question(BaseModel):
    field: str
    question: str


class ExtractRequest(BaseModel):
    notes: str = Field(min_length=1, max_length=5000)
    mode: Literal["api", "demo"] = "api"


class ExtractResponse(BaseModel):
    fields: dict[str, FieldDraft]
    questions: list[Question] = Field(default_factory=list)
    lang: Literal["sv", "en"] = "en"
    mode: Literal["api", "demo"]          # what was actually used
    model: str | None = None
    latency_ms: int = 0
    notice: str | None = None             # e.g. why we fell back to demo


class SessionLog(BaseModel):
    """One finished test session, sent by the frontend on submit."""
    id: str = Field(max_length=64)
    participant: str | None = Field(default=None, max_length=32)
    mode: str | None = None
    model: str | None = None
    uiLang: str | None = None
    durationMs: int | None = None
    counts: dict[str, int] = Field(default_factory=dict)
    notes: str = ""
    finalFields: dict[str, Any] = Field(default_factory=dict)
    events: list[dict[str, Any]] = Field(default_factory=list)
