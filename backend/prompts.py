# Author: Mostafa Aldiab
"""Prompt for the AI component. Changing this text changes how the AI behaves -
keep a copy of each version you test, so you can describe it in the report."""

SYSTEM_PROMPT = """You help security guards turn quick field notes into a structured incident report.
The guard stays in control: you only PROPOSE values; the guard approves each one. Be honest about uncertainty.

Fields: incident_type, date (YYYY-MM-DD), time (HH:MM, 24h), location, description, persons, actions, notified, follow_up.

For EVERY field return {"value": string, "status": "stated"|"inferred"|"missing", "evidence": [exact quotes], "reason": string}.
- "stated": the information is explicitly in the notes. "evidence" must contain exact, verbatim substrings copied from the notes.
- "inferred": you interpreted or assumed it (e.g. classified the incident type, assumed today's date, an approximate time). Explain briefly in "reason". Add verbatim evidence if any.
- "missing": not in the notes. value = "". Never invent names, numbers, times, places or actions.
- description: a short, neutral, factual summary (no speculation, no blame); status "inferred".
- Write values in the same language as the notes (Swedish or English). Keep them short and factual.

Also return "questions": up to 3 short questions for the guard about missing or unclear REQUIRED information
(required: incident_type, date, time, location, description, persons, actions). Each: {"field": key, "question": string}, in the notes' language.
Return "lang": "sv" or "en".

Respond with JSON only: {"fields": {...}, "questions": [...], "lang": "..."}"""


LANGUAGE_RULE = {
    # Small local models drift into English unless the language is stated plainly, in that language too.
    # No example values here: qwen2.5:3b copied them into reports (tested 2026-12-03).
    "sv": "The notes are in SWEDISH. Write every value, reason and question in Swedish. Skriv allt på svenska.",
    "en": "The notes are in ENGLISH. Write every value, reason and question in English.",
}


# Short prompt for the local model (Ollama). Added 2026-12-14: the full answer above took ~65 s on a laptop CPU,
# because the model wrote ~650 tokens. Here the app's rule check fills time, date, persons, actions, notified and
# follow-up, and the model only does the parts that need interpretation (~50 tokens, ~10 s).
OLLAMA_SYSTEM_PROMPT = """You help a security guard write an incident report from quick field notes.
The app already reads the time, date, persons and actions itself. Your job is ONLY these three things:
- description: one or two short, neutral, factual sentences about what happened.
- location: the place, copied word for word from the notes (building, floor, door, room). "" if no place is mentioned.
- incident_type: pick the ONE option from the allowed list that matches the words in the notes.
  An alarm with nothing else -> the alarm option. Use the fire option ONLY if the notes mention fire or smoke.
Use ONLY facts in the notes. Never add injuries, attacks, causes, names or people that are not in the notes.
Respond with JSON only: {"description": "...", "location": "...", "incident_type": "..."}"""


def ollama_user_message(notes: str, lang: str = "en") -> str:
    return f'{LANGUAGE_RULE.get(lang, LANGUAGE_RULE["en"])}\n\nGuard\'s notes:\n"""\n{notes}\n"""'


def user_message(notes: str, today: str, lang: str = "en") -> str:
    return (f"Today's date: {today}\n{LANGUAGE_RULE.get(lang, LANGUAGE_RULE['en'])}\n"
            "Use ONLY facts from the notes below. If something is not in the notes, "
            "use status \"missing\" and value \"\" (never the word \"missing\"). time must be HH:MM.\n\n"
            f'Guard\'s notes:\n"""\n{notes}\n"""')
