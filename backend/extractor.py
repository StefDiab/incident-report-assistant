# Author: Mostafa Aldiab
"""Chooses between the real AI and the offline demo, and cleans up the result
so the frontend always gets the same shape."""
import logging
import re
import time
from datetime import date

from . import ai_providers as ai_client  # all AI code lives in ai_providers.py
from .demo_extractor import extract_demo, is_swedish
from .schemas import FIELD_KEYS, REQUIRED_FIELDS, ExtractResponse, FieldDraft, Question

log = logging.getLogger("uvicorn.error")  # shows up in the server terminal

DEFAULT_QUESTIONS = {
    "sv": {"incident_type": "Vilken typ av händelse var det?", "date": "Vilket datum hände det?",
           "time": "Vilken tid hände det?", "location": "Var exakt hände det (byggnad, plan, dörr)?",
           "description": "Beskriv kort vad som hände.", "persons": "Var några personer inblandade eller på plats?",
           "actions": "Vad gjorde du på plats?"},
    "en": {"incident_type": "What kind of incident was it?", "date": "What date did it happen?",
           "time": "What time did it happen?", "location": "Where exactly did it happen (building, floor, door)?",
           "description": "Briefly describe what happened.", "persons": "Were any people involved or present?",
           "actions": "What did you do on site?"},
}


# Words small models write instead of leaving a field empty.
PLACEHOLDERS = {"missing", "saknas", "unknown", "okänt", "okänd", "n/a", "na", "none", "null", "-", "?",
                "not mentioned", "not specified", "ej angivet", "inte angivet", "ingen uppgift", "not stated",
                "inte beskrivet", "ej beskrivet", "not described", "okänd typ", "unknown type"}

FACT_FIELDS = {"time", "location", "persons"}
APPROX = r"\b(runt|omkring|cirka|ca|ungefär|around|about|approx)"
APPROX_REASON = {"sv": "Ungefärlig tid – ange exakt tid om du vet den", "en": "Approximate time – add the exact time if you know it"}
TODAY_REASON = {"sv": "Står inte i anteckningarna – antar dagens datum (passets datum)",
                "en": "Not in the notes – assumed today's date (shift date)"}

RULE_REASON = {"sv": "Hittat av appens regelkontroll (inte AI:n) – kontrollera",
               "en": "Found by the app's rule check (not the AI) – please check"}


def clean_time(value: str) -> tuple[str, bool]:
    """'23.40' -> '23:40', '1' -> '01:00'. Returns (value, changed_a_lot) – a bare hour is only a guess."""
    m = re.fullmatch(r"(?:kl\.?\s*)?([01]?\d|2[0-3])(?:[:.]([0-5]\d))?", value.strip(), re.IGNORECASE)
    if not m:
        return value, False
    return f"{int(m.group(1)):02d}:{m.group(2) or '00'}", m.group(2) is None


def fill_gaps(fields: dict[str, FieldDraft], notes: str, lang: str) -> None:
    """Small local models often miss plain facts ("inga personer", "23.40"). If the AI left a field empty
    (or only guessed the time) and the rule-based check finds it word for word in the notes, use that –
    clearly marked as found by the rule check, so the guard knows where it came from."""
    rules = extract_demo(notes)["fields"]
    for key, x in rules.items():
        if x.get("status") != "stated" or not x.get("evidence"):
            continue
        # Facts found word for word beat an AI guess for these fields (e.g. AI guessed "nobody" but notes say "berusad man").
        if fields[key].status == "missing" or (key in FACT_FIELDS and fields[key].status != "stated"):
            fields[key] = FieldDraft(value=x["value"], status="stated", evidence=x["evidence"], reason=RULE_REASON[lang])


def normalise(raw: dict, notes: str, ai_questions: bool = True) -> tuple[dict[str, FieldDraft], list[Question], str]:
    """Make the AI output safe to show: known fields only, evidence must really be in the notes,
    'stated' without a verifiable quote is downgraded to 'inferred', missing required fields get a question."""
    lang = "sv" if is_swedish(notes) else (raw.get("lang") if raw.get("lang") in ("sv", "en") else "en")
    low = notes.lower()
    raw_fields = raw.get("fields") if isinstance(raw.get("fields"), dict) else {}
    fields: dict[str, FieldDraft] = {}
    for key in FIELD_KEYS:
        x = raw_fields.get(key) or {}
        if not isinstance(x, dict):  # small models sometimes answer "time": "23:40" -> treat as a guess
            x = {"value": x, "status": "inferred"}
        value = str(x.get("value") or "").strip()
        if value.lower().strip(" .") in PLACEHOLDERS:
            value = ""
        ev = x.get("evidence") or []
        ev = [str(e) for e in (ev if isinstance(ev, list) else [ev]) if e and str(e).lower() in low]
        status = "missing" if not value else ("stated" if x.get("status") == "stated" else "inferred")
        if status == "stated" and not ev:
            status = "inferred"
        reason = str(x.get("reason") or "")
        if key == "time" and value:
            value, only_hour = clean_time(value)
            if not re.fullmatch(r"\d{2}:\d{2}", value) or not ev:   # "runt 1"/"natt", or a time with no support in the notes
                value, status, ev = "", "missing", []
            elif only_hour or any(re.search(APPROX, e, re.IGNORECASE) for e in ev):
                status = "inferred"
                reason = reason or APPROX_REASON[lang]
        if key == "date" and not value:   # the report is written during the shift -> today, clearly marked as a guess
            value, status, reason = date.today().isoformat(), "inferred", TODAY_REASON[lang]
        fields[key] = FieldDraft(value=value, status=status, evidence=ev, reason=reason)
    fill_gaps(fields, notes, lang)

    raw_questions = raw.get("questions") if ai_questions and isinstance(raw.get("questions"), list) else []
    questions = [Question(field=q["field"], question=str(q["question"]))
                 for q in raw_questions
                 if isinstance(q, dict) and q.get("field") in FIELD_KEYS and q.get("question")
                 and fields[q["field"]].status == "missing"]
    for key in REQUIRED_FIELDS:
        if fields[key].status == "missing" and not any(q.field == key for q in questions):
            questions.append(Question(field=key, question=DEFAULT_QUESTIONS[lang][key]))
    return fields, questions, lang


def extract(notes: str, mode: str = "api") -> ExtractResponse:
    t0 = time.perf_counter()
    used, model, notice = "demo", None, None

    if mode == "api" and not ai_client.ai_available():
        notice = f"No API key or model set for '{ai_client.provider()}' in .env – using offline demo."
        raw = extract_demo(notes)
    elif mode == "api":
        try:
            raw = ai_client.extract_with_ai(notes)
            # inside try: odd AI output must not crash the server.
            # Small local models write poor questions (e.g. broken Swedish) -> use the app's own questions.
            fields, questions, lang = normalise(raw, notes, ai_questions=ai_client.provider() != "ollama")
            used, model = "api", f"{ai_client.provider()}/{ai_client.model_name()}"
        except Exception as e:  # network, API or JSON error -> never leave the guard stuck
            log.error("AI call failed: %s: %s", type(e).__name__, e)
            notice = f"AI call failed ({type(e).__name__}: {str(e)[:160]}) – using offline demo."
            raw = extract_demo(notes)
    else:
        raw = extract_demo(notes)

    if used == "demo":
        fields, questions, lang = normalise(raw, notes)
    return ExtractResponse(fields=fields, questions=questions, lang=lang, mode=used, model=model,
                           latency_ms=int((time.perf_counter() - t0) * 1000), notice=notice)
