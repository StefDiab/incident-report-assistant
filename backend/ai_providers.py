# Author: Mostafa Aldiab
"""Calls the AI model and returns the parsed JSON draft.

Choose the provider in .env with AI_PROVIDER:
    gemini    - Google Gemini API (free tier, key from aistudio.google.com)
    groq      - Groq (free tier, key from console.groq.com)
    ollama    - local model with Ollama (free, data never leaves the computer)
    anthropic - Claude (paid credits, key from console.anthropic.com)

Gemini uses Google's own REST API (works with both AIza... and AQ.... keys) and retries when Google is busy (503).
Ollama uses its own local API (http://localhost:11434). Groq uses its OpenAI-compatible endpoint.
List the model names your key can use:  python -m backend.list_models
"""
import json
import os
import re
from datetime import date

from .prompts import SYSTEM_PROMPT, user_message

PROVIDERS = {
    "gemini": {"base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
               "key_env": "GEMINI_API_KEY", "model_env": "GEMINI_MODEL"},
    "groq": {"base_url": "https://api.groq.com/openai/v1",
             "key_env": "GROQ_API_KEY", "model_env": "GROQ_MODEL"},
    "ollama": {"base_url": "http://localhost:11434",
               "key_env": None, "model_env": "OLLAMA_MODEL", "default_model": "qwen2.5:3b"},
    "anthropic": {"base_url": None, "key_env": "ANTHROPIC_API_KEY", "model_env": "ANTHROPIC_MODEL",
                  "default_model": "claude-haiku-5-5"},
}


def provider() -> str:
    p = os.getenv("AI_PROVIDER", "").strip().lower()
    if p in PROVIDERS:
        return p
    return "anthropic" if os.getenv("ANTHROPIC_API_KEY", "").strip() else "gemini"


def _cfg() -> dict:
    return PROVIDERS[provider()]


def api_key() -> str:
    env = _cfg()["key_env"]
    return os.getenv(env, "").strip() if env else "ollama"


def model_name() -> str:
    cfg = _cfg()
    return os.getenv(cfg["model_env"], "").strip() or cfg.get("default_model", "")


def ai_available() -> bool:
    """True when the chosen provider has what it needs (a real-looking key and a model name)."""
    return bool(model_name()) and (provider() == "ollama" or key_problem() is None)


def key_problem() -> str | None:
    """Explain what is wrong with the key in .env, or None if it looks usable."""
    if provider() == "ollama":
        return None
    key, env = api_key(), _cfg()["key_env"]
    if not key:
        return f"{env} is empty in .env"
    if "din-nyckel" in key.lower() or key.lower().startswith(("your-", "<", "sk-ant-din")):
        return f"{env} in .env still holds the example text – paste your real key"
    if not key.isascii() or " " in key:
        return f"{env} in .env contains spaces or letters like å/ä/ö – a real key never does"
    return None


def _parse(text: str) -> dict:
    match = re.search(r"\{[\s\S]*\}", text or "")
    if not match:
        raise ValueError("AI response contained no JSON")
    return json.loads(match.group(0))


def extract_with_ai(notes: str) -> dict:
    """Send the notes to the chosen model and return its JSON answer as a dict.
    Raises an exception on network/API/parsing errors (caller falls back to the demo)."""
    from .demo_extractor import is_swedish
    msg = user_message(notes, date.today().isoformat(), "sv" if is_swedish(notes) else "en")

    if provider() == "anthropic":
        import anthropic  # imported here so the app still starts without the package
        client = anthropic.Anthropic(api_key=api_key(), timeout=30.0)
        res = client.messages.create(model=model_name(), max_tokens=1500, system=SYSTEM_PROMPT,
                                     messages=[{"role": "user", "content": msg}])
        return _parse("".join(getattr(b, "text", "") for b in res.content))

    if provider() == "gemini":
        return _parse(_gemini_generate(msg))
    if provider() == "ollama":
        return _parse(_ollama_chat(msg))

    from openai import BadRequestError, OpenAI
    client = OpenAI(api_key=api_key(), base_url=_cfg()["base_url"], timeout=60.0)
    args = dict(model=model_name(), temperature=0.2,
                messages=[{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": msg}])
    try:
        res = client.chat.completions.create(response_format={"type": "json_object"}, **args)
    except BadRequestError:
        res = client.chat.completions.create(**args)  # some models do not support JSON mode
    return _parse(res.choices[0].message.content)


GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta"


def _gemini_headers() -> dict:
    # Google's own header works for both key formats (AIza... and the newer AQ....)
    return {"x-goog-api-key": api_key(), "content-type": "application/json"}


def gemini_error(res) -> str:
    try:
        return res.json()["error"]["message"]
    except Exception:
        return res.text[:200]


def _gemini_generate(msg: str) -> str:
    import httpx
    model = model_name().removeprefix("models/")
    body = {
        "systemInstruction": {"parts": [{"text": SYSTEM_PROMPT}]},
        "contents": [{"role": "user", "parts": [{"text": msg}]}],
        "generationConfig": {"temperature": 0.2, "responseMimeType": "application/json"},
    }
    import time
    for attempt in range(3):  # Google sometimes answers 503 "model overloaded" – wait and try again
        res = httpx.post(f"{GEMINI_URL}/models/{model}:generateContent", headers=_gemini_headers(), json=body, timeout=60)
        if res.status_code not in (429, 500, 503) or attempt == 2:
            break
        time.sleep(1.5 * (attempt + 1))
    if res.status_code != 200:
        raise RuntimeError(f"Gemini {res.status_code}: {gemini_error(res)}")
    parts = res.json()["candidates"][0]["content"]["parts"]
    return "".join(p.get("text", "") for p in parts)


def gemini_models() -> list[str]:
    """Model names this key may use for text generation."""
    import httpx
    res = httpx.get(f"{GEMINI_URL}/models", headers=_gemini_headers(), params={"pageSize": 200}, timeout=30)
    if res.status_code != 200:
        raise RuntimeError(f"Gemini {res.status_code}: {gemini_error(res)}")
    return sorted(m["name"].removeprefix("models/") for m in res.json().get("models", [])
                  if "generateContent" in m.get("supportedGenerationMethods", []))


def ollama_url() -> str:
    return os.getenv("OLLAMA_URL", "").strip().rstrip("/").removesuffix("/v1") or PROVIDERS["ollama"]["base_url"]


def _report_schema() -> dict:
    """JSON schema for the answer. Ollama uses it to force small models into the right shape
    (without it qwen2.5:3b sometimes answers "time": "23:40" instead of {"value": ..., "status": ...})."""
    from .schemas import FIELD_KEYS
    field = {"type": "object", "required": ["value", "status", "evidence", "reason"], "properties": {
        "value": {"type": "string"}, "status": {"type": "string", "enum": ["stated", "inferred", "missing"]},
        "evidence": {"type": "array", "items": {"type": "string"}}, "reason": {"type": "string"}}}
    return {"type": "object", "required": ["fields", "questions", "lang"], "properties": {
        "fields": {"type": "object", "required": FIELD_KEYS, "properties": {k: field for k in FIELD_KEYS}},
        "questions": {"type": "array", "items": {"type": "object", "required": ["field", "question"], "properties": {
            "field": {"type": "string", "enum": FIELD_KEYS}, "question": {"type": "string"}}}},
        "lang": {"type": "string", "enum": ["sv", "en"]}}}


def _ollama_chat(msg: str) -> str:
    import httpx
    body = {"model": model_name(), "stream": False, "format": _report_schema(), "options": {"temperature": 0.2},
            "messages": [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": msg}]}
    try:
        res = httpx.post(f"{ollama_url()}/api/chat", json=body, timeout=180)  # small local models can be slow on CPU
    except httpx.ConnectError:
        raise RuntimeError("Ollama is not running – start the Ollama app (or run 'ollama serve')")
    if res.status_code != 200:
        raise RuntimeError(f"Ollama {res.status_code}: {res.text[:200]}")
    return res.json()["message"]["content"]


def ollama_models() -> list[str]:
    import httpx
    try:
        res = httpx.get(f"{ollama_url()}/api/tags", timeout=10)
    except httpx.ConnectError:
        raise RuntimeError("Ollama is not running – start the Ollama app (or run 'ollama serve')")
    if res.status_code != 200:
        raise RuntimeError(f"Ollama {res.status_code}: {res.text[:200]}")
    return sorted(m["name"] for m in res.json().get("models", []))

