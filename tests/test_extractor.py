# Author: Mostafa Aldiab
"""Tests for the offline extractor and the AI-output clean-up."""
from backend.demo_extractor import extract_demo
from backend.extractor import extract, normalise


def values(notes):
    return {k: v["value"] for k, v in extract_demo(notes)["fields"].items()}


def test_english_door_case():
    v = values("door B3 open 02:14, nobody inside, closed it and locked. checked rest of floor 2 all ok")
    assert v["time"] == "02:14"
    assert v["location"] == "Door B3 (floor 2)"
    assert v["incident_type"] == "Unsecured door"
    assert v["persons"] == "No persons found on site"


def test_swedish_alarm_case():
    r = extract_demo("larm lastkajen 23.40, rond gjord, inga personer. krossad ruta i port 4. ringde larmcentralen och kunden. behöver repareras")
    v = {k: x["value"] for k, x in r["fields"].items()}
    assert r["lang"] == "sv"
    assert v["time"] == "23:40"
    assert v["location"] == "Lastkajen (port 4)"   # "23" must not be read as part of the place
    assert "Skadegörelse" in v["incident_type"]
    assert v["follow_up"] == "Behöver repareras"


def test_approximate_time_is_a_guess():
    r = extract_demo("berusad man i receptionen runt 1, skrek och störde")
    assert r["fields"]["time"]["value"] == "01:00"
    assert r["fields"]["time"]["status"] == "inferred"


def test_graffiti_is_recognised():
    assert values("2 ungdomar klottrade på grind 2 ca 21")["incident_type"] == "Skadegörelse"


def test_missing_info_creates_questions():
    res = extract("larmet gick, kollade runt, hittade inget", mode="demo")
    asked = {q.field for q in res.questions}
    assert {"time", "location", "persons"} <= asked
    assert res.mode == "demo"


def test_ai_cannot_claim_stated_without_real_quote():
    """If the AI says 'stated' but its quote is not in the notes, it is not shown as fact.
    For the time (since 2026-12-03) an unsupported value is removed and the guard is asked instead."""
    raw = {"fields": {"time": {"value": "03:00", "status": "stated", "evidence": ["kl 03:00"]},
                      "incident_type": {"value": "Larm", "status": "stated", "evidence": ["larm kl 9"]}}, "lang": "sv"}
    fields, questions, _ = normalise(raw, "larm på natten, inga personer")
    assert fields["incident_type"].status == "inferred" and fields["incident_type"].evidence == []
    assert fields["time"].status == "missing" and any(q.field == "time" for q in questions)


def test_api_mode_without_key_falls_back(monkeypatch):
    monkeypatch.setenv("AI_PROVIDER", "gemini")
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    res = extract("door B3 open 02:14", mode="api")
    assert res.mode == "demo"
    assert res.notice


def test_api_mode_uses_ai_when_available(monkeypatch):
    from backend import ai_providers as ai_client
    monkeypatch.setattr(ai_client, "ai_available", lambda: True)
    monkeypatch.setattr(ai_client, "extract_with_ai", lambda notes: {
        "fields": {"time": {"value": "02:14", "status": "stated", "evidence": ["02:14"]}},
        "questions": [], "lang": "en"})
    res = extract("door B3 open 02:14", mode="api")
    assert res.mode == "api"
    assert res.fields["time"].status == "stated"


def test_ai_error_falls_back(monkeypatch):
    from backend import ai_providers as ai_client
    monkeypatch.setattr(ai_client, "ai_available", lambda: True)

    def boom(notes):
        raise TimeoutError("network down")
    monkeypatch.setattr(ai_client, "extract_with_ai", boom)
    res = extract("door B3 open 02:14", mode="api")
    assert res.mode == "demo"
    assert "TimeoutError" in res.notice


def test_long_sentence_without_commas_is_split():
    """Phone test 2026-11-25: one long sentence ended up in every field."""
    n = ("en person dricker öl utanför Systembolaget och polisen behöver en kalas och han har också "
         "gjort inbrott i den 17.52 och vi behöver göra kontroll")
    v = values(n)
    assert v["time"] == "17:52"
    assert v["persons"] == "En person dricker öl utanför Systembolaget"
    assert v["notified"] == "Polisen behöver en kalas"
    assert "Systembolaget" not in v["follow_up"]


def test_placeholder_key_is_not_treated_as_real(monkeypatch):
    """Found 2026-12-03: .env still held the example text instead of a key."""
    from backend import ai_providers as ai_client
    monkeypatch.setenv("AI_PROVIDER", "anthropic")
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-ant-din-nyckel")
    assert ai_client.ai_available() is False


def test_free_provider_needs_key_and_model(monkeypatch):
    from backend import ai_providers as ai_client
    monkeypatch.setenv("AI_PROVIDER", "gemini")
    monkeypatch.setenv("GEMINI_API_KEY", "AIza-test")
    monkeypatch.setenv("GEMINI_MODEL", "")
    assert ai_client.ai_available() is False
    monkeypatch.setenv("GEMINI_MODEL", "some-model")
    assert ai_client.ai_available() is True
    assert ai_client.PROVIDERS["gemini"]["base_url"].startswith("https://generativelanguage.googleapis.com")


def test_example_text_with_swedish_letters_is_caught(monkeypatch):
    """Found 2026-12-03: 'din-nyckel-här' crashed the HTTP header with UnicodeEncodeError."""
    from backend import ai_providers as ai_client
    monkeypatch.setenv("AI_PROVIDER", "gemini")
    monkeypatch.setenv("GEMINI_MODEL", "m")
    monkeypatch.setenv("GEMINI_API_KEY", "din-nyckel-här")
    assert "example text" in ai_client.key_problem()
    assert ai_client.ai_available() is False


def test_gemini_uses_google_header_and_parses_reply(monkeypatch):
    """Gemini is called with x-goog-api-key so the newer AQ.... keys work."""
    import httpx
    from backend import ai_providers as ai_client
    from backend.extractor import extract
    monkeypatch.setenv("AI_PROVIDER", "gemini")
    monkeypatch.setenv("GEMINI_API_KEY", "AQ.test-key")
    monkeypatch.setenv("GEMINI_MODEL", "models/some-flash")
    seen = {}

    def fake_post(url, headers, json, timeout):
        seen["url"], seen["headers"] = url, headers
        reply = '{"fields":{"time":{"value":"02:14","status":"stated","evidence":["02:14"]}},"questions":[],"lang":"en"}'
        return httpx.Response(200, json={"candidates": [{"content": {"parts": [{"text": reply}]}}]})
    monkeypatch.setattr(httpx, "post", fake_post)
    res = extract("door B3 open 02:14", mode="api")
    assert res.mode == "api"
    assert seen["headers"]["x-goog-api-key"] == "AQ.test-key"
    assert seen["url"].endswith("/models/some-flash:generateContent")
    assert res.fields["time"].status == "stated"


def test_gemini_bad_key_falls_back_with_reason(monkeypatch):
    import httpx
    from backend.extractor import extract
    monkeypatch.setenv("AI_PROVIDER", "gemini")
    monkeypatch.setenv("GEMINI_API_KEY", "AQ.bad")
    monkeypatch.setenv("GEMINI_MODEL", "some-flash")
    monkeypatch.setattr(httpx, "post", lambda *a, **k: httpx.Response(400, json={"error": {"message": "API key not valid."}}))
    res = extract("door B3 open 02:14", mode="api")
    assert res.mode == "demo"
    assert "API key not valid" in res.notice


def test_ollama_native_call(monkeypatch):
    import httpx
    from backend.extractor import extract
    monkeypatch.setenv("AI_PROVIDER", "ollama")
    monkeypatch.setenv("OLLAMA_MODEL", "qwen2.5:3b")
    seen = {}

    def fake_post(url, json, timeout):
        seen["url"], seen["body"] = url, json
        reply = '{"incident_type":"Unsecured door","location":"door B3","description":"Door B3 was found open."}'
        return httpx.Response(200, json={"message": {"role": "assistant", "content": reply}})
    monkeypatch.setattr(httpx, "post", fake_post)
    res = extract("door B3 open 02:14", mode="api")
    assert res.mode == "api" and res.model == "ollama/qwen2.5:3b"
    assert seen["url"] == "http://localhost:11434/api/chat"
    assert seen["body"]["format"]["required"] == ["description", "location", "incident_type"]  # short answer = fast
    assert "Unsecured door" in seen["body"]["format"]["properties"]["incident_type"]["enum"]  # fixed list
    assert seen["body"]["keep_alive"]                                                          # model stays loaded


def test_ollama_hybrid_facts_from_rules_and_ai_marked_as_guess(monkeypatch):
    """2026-12-14: the local model only writes type/location/description (65 s -> ~10 s); facts come from the rules."""
    import httpx
    monkeypatch.setenv("AI_PROVIDER", "ollama")
    monkeypatch.setenv("OLLAMA_MODEL", "qwen2.5:3b")
    reply = '{"incident_type":"Skadegörelse","location":"utanför Systembolaget","description":"Larm vid lastkajen, en ruta var krossad."}'
    monkeypatch.setattr(httpx, "post", lambda url, json, timeout: httpx.Response(
        200, json={"message": {"role": "assistant", "content": reply}}))
    res = extract("larm utanför Systembolaget 23.40, inga personer, krossad ruta, ringde larmcentralen", mode="api")
    f = res.fields
    assert res.mode == "api" and res.lang == "sv"
    assert f["time"].value == "23:40" and "regelkontroll" in f["time"].reason      # rule check, labelled as such
    assert f["persons"].status == "stated" and f["notified"].status == "stated"
    assert "Skadegörelse" in f["incident_type"].value and "krossad" in f["incident_type"].evidence  # keyword rule
    assert f["location"].value == "Utanför Systembolaget" and f["location"].status == "stated"  # unknown to the rules, copied from the notes
    assert f["description"].status == "inferred" and "AI" in f["description"].reason


def _ollama_reply(monkeypatch, reply):
    import httpx
    monkeypatch.setenv("AI_PROVIDER", "ollama")
    monkeypatch.setenv("OLLAMA_MODEL", "qwen2.5:3b")
    monkeypatch.setattr(httpx, "post", lambda url, json, timeout: httpx.Response(
        200, json={"message": {"role": "assistant", "content": reply}}))


def test_ollama_wrong_type_and_invented_place_are_not_used(monkeypatch):
    """Tested 2026-12-14: qwen2.5:3b chose "Theft" for an open door and wrote "Ingen angiven plats" as a place."""
    _ollama_reply(monkeypatch, '{"description":"Alarm, nothing found.","location":"Ingen angiven plats","incident_type":"Theft"}')
    res = extract("alarm went off, checked around, found nothing", mode="api")
    assert res.fields["incident_type"].value == "Alarm activation"        # keyword rule beats the model
    assert res.fields["location"].status == "missing"                     # not in the notes -> dropped, guard is asked
    assert any(q.field == "location" for q in res.questions)


def test_ollama_type_used_when_rules_find_no_keyword(monkeypatch):
    _ollama_reply(monkeypatch, '{"description":"A man fell on the stairs.","location":"stairs","incident_type":"Medical / injury"}')
    res = extract("man fell on the stairs, helped him up", mode="api")
    assert res.fields["incident_type"].value == "Medical / injury" and res.fields["incident_type"].status == "inferred"


def test_flat_ai_answer_does_not_crash():
    """Found 2026-12-03: qwen2.5:3b answered "time": "23:40" instead of an object -> server error 500."""
    raw = {"fields": {"time": "23:40", "location": "lastkajen"}, "questions": "none", "lang": "sv"}
    fields, questions, _ = normalise(raw, "larm lastkajen 23.40")
    assert fields["time"].value == "23:40" and fields["time"].status == "stated"  # confirmed word for word by the rule check
    assert {q.field for q in questions} >= {"persons", "actions"}


def test_ollama_not_running_gives_clear_reason(monkeypatch):
    import httpx
    from backend.extractor import extract
    monkeypatch.setenv("AI_PROVIDER", "ollama")
    monkeypatch.setenv("OLLAMA_MODEL", "qwen2.5:3b")

    def refuse(*a, **k):
        raise httpx.ConnectError("refused")
    monkeypatch.setattr(httpx, "post", refuse)
    res = extract("door B3 open 02:14", mode="api")
    assert res.mode == "demo" and "Ollama is not running" in res.notice


def test_gemini_retries_when_busy(monkeypatch):
    import httpx
    import time
    from backend.extractor import extract
    monkeypatch.setenv("AI_PROVIDER", "gemini")
    monkeypatch.setenv("GEMINI_API_KEY", "AQ.ok")
    monkeypatch.setenv("GEMINI_MODEL", "gemini-flash-latest")
    monkeypatch.setattr(time, "sleep", lambda s: None)
    calls = []
    reply = '{"fields":{},"questions":[],"lang":"en"}'

    def flaky(url, headers, json, timeout):
        calls.append(1)
        if len(calls) == 1:
            return httpx.Response(503, json={"error": {"message": "The model is overloaded."}})
        return httpx.Response(200, json={"candidates": [{"content": {"parts": [{"text": reply}]}}]})
    monkeypatch.setattr(httpx, "post", flaky)
    res = extract("door B3 open 02:14", mode="api")
    assert res.mode == "api" and len(calls) == 2


def test_dictated_text_without_commas_is_not_copied_to_every_field():
    """Found 2026-12-03: a long dictated sentence ended up, word for word, in persons/actions/notified/follow_up."""
    n = ("vid klockan åtta personen har skadat sig and Ica Maxi äldre kontorutfördes utan anmarkering huvudman "
         "kontaktades polisen tillkalla larm A tiden var 30.45 vid ICA Maxi bland byggnad 1 plan 1 tre personer "
         "var på plats klockan 8.45 Rapport för att visa Vi har kontrollerat hela plats dörren låste efter det "
         "uppföljning utfördes")
    v = values(n)
    longest = max(len(v[k].split()) for k in ("persons", "actions", "notified", "follow_up"))
    assert longest <= 10
    assert len({v[k] for k in ("persons", "actions", "notified", "follow_up")}) == 4
    assert "polisen" in v["notified"] and "personer" in v["persons"]


def test_small_model_quirks_are_cleaned_up():
    """Found 2026-12-03 with qwen2.5:3b: the word "missing" as a value, time "1", AI missing "inga personer"."""
    raw = {"fields": {"time": {"value": "1", "status": "stated", "evidence": ["1"]},
                      "location": {"value": "missing", "status": "inferred"},
                      "persons": {"value": "", "status": "missing"}},
           "questions": [{"field": "persons", "question": "Var var personer present?"}], "lang": "en"}
    fields, questions, lang = normalise(raw, "berusad man i receptionen runt 1, inga personer skadade", ai_questions=False)
    assert lang == "sv"                                   # language comes from the notes, not the model
    assert fields["time"].value == "01:00" and fields["time"].status == "inferred"
    assert fields["location"].value == "Receptionen"      # "missing" dropped, then filled by the rule check
    assert fields["persons"].status == "stated" and "regelkontroll" in fields["persons"].reason
    assert all("present" not in q.question for q in questions)  # the model's poor questions are not used


def test_prompt_states_the_language():
    from backend.prompts import user_message
    assert "SWEDISH" in user_message("larm vid porten", "2026-12-03", "sv")


def test_invented_time_is_dropped_and_date_defaults_to_today():
    """Found 2026-12-03: qwen2.5:3b invented "22:00" for notes with no time, and left the date empty."""
    from datetime import date
    raw = {"fields": {"time": {"value": "22:00", "status": "inferred"}, "date": {"value": "", "status": "missing"}}}
    fields, questions, _ = normalise(raw, "larmet gick, kollade runt, hittade inget", ai_questions=False)
    assert fields["time"].status == "missing" and any(q.field == "time" for q in questions)
    assert fields["date"].value == date.today().isoformat() and fields["date"].status == "inferred"


def test_approximate_time_from_ai_is_a_guess():
    raw = {"fields": {"time": {"value": "01:00", "status": "stated", "evidence": ["runt 1"]}}}
    fields, _, _ = normalise(raw, "berusad man i receptionen runt 1", ai_questions=False)
    assert fields["time"].value == "01:00" and fields["time"].status == "inferred"
