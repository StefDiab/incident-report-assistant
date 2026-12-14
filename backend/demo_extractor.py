# Author: Mostafa Aldiab
"""Offline, rule-based extractor ("Wizard-of-Oz" fallback).

Used when there is no API key, when the AI call fails, or when the test leader
chooses demo mode. It is deliberately simple: it makes realistic mistakes,
which is useful when testing whether guards notice AI errors.
"""
import re
from datetime import date

FLAGS = re.IGNORECASE


def is_swedish(n: str) -> bool:
    return bool(re.search(r"[åäö]|\b(och|inga|ingen|vid|ringde|larm\w*|gjord|gick|runt)\b", n, FLAGS))


def segments(n: str) -> list[str]:
    """Split notes into short clauses: on , ; . and on 'och/and/men/but' (guards often write without commas)."""
    return [s.strip() for s in re.split(r"(?:[,;\n]|\.(?!\d)|\s(?:och|and|men|but)\s)+", n, flags=FLAGS) if s.strip()]


def sentences(n: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?:[;\n]|\.(?!\d))+", n) if s.strip()]


def clip_around(seg: str, pattern: str) -> str:
    """Dictated notes often have no commas: then one segment is the whole text and would land in every field.
    For long segments keep only the words around the keyword (3 before, 6 after)."""
    words = seg.split()
    m = re.search(pattern, seg, FLAGS)
    if len(words) <= 12 or not m:
        return seg
    wi = len(seg[:m.start()].split())
    return " ".join(words[max(0, wi - 3):wi + 7])


def segs_matching(n: str, pattern: str) -> list[str]:
    out = []
    for s in segments(n):
        if re.search(pattern, s, FLAGS):
            c = clip_around(s, pattern)
            if c not in out:
                out.append(c)
    return out


def cap(s: str) -> str:
    s = s.strip()
    return s[:1].upper() + s[1:] if s else s


TYPES = [
    (r"\b(break[- ]?in|forced|inbrott|uppbrut\w*|intrång)", "Break-in / intrusion", "Inbrott / intrång"),
    (r"\b(fire|smoke|brand\w*|rök)\b", "Fire / smoke", "Brand / rök"),
    (r"\b(injur\w*|ambulance|medical|skadad|ambulans|sjuk\w*)", "Medical / injury", "Sjukdom / skada"),
    (r"\b(threat\w*|fight\w*|drunk|shout\w*|disturb\w*|hotade|hotfull|bråk\w*|berusad|skrek|störde|stör)\b",
     "Disturbance", "Ordningsstörning"),
    (r"\b(theft|stole\w*|shoplift\w*|stöld|snatt\w*)", "Theft", "Stöld"),
    (r"\b(vandal\w*|graffiti|klott\w*|krossad\w*|broken window|smashed)", "Vandalism / damage", "Skadegörelse"),
    (r"\b(alarm|larm\w*)", "Alarm activation", "Larm"),
    (r"\b(door|dörr\w*|gate|port\w*)\b[^.,;]*?\b(open|unlocked|öppen|öppet|olåst|uppställd)",
     "Unsecured door", "Öppen/olåst dörr"),
]

LOCATION = (r"\b(door|dörr(?:en)?|gate|grind(?:en)?|port(?:en)?|entrance|entrén?|ingång(?:en)?|room|rum(?:met)?"
            r"|floor|våning|plan|garage(?:t)?|parking|parkering(?:en)?|loading dock|lastkaj(?:en)?|reception(?:en)?"
            r"|lobby|stairwell|trapphus(?:et)?|office|kontor(?:et)?)(\s+[A-ZÅÄÖ]?\d+[A-Za-z]?(?![.:]\d))?(?!\w)")


def extract_demo(n: str) -> dict:
    sv = is_swedish(n)
    F: dict[str, dict] = {}

    # time
    m = re.search(r"\b([01]?\d|2[0-3])[:.]([0-5]\d)\b", n)
    if m:
        F["time"] = {"value": f"{int(m.group(1)):02d}:{m.group(2)}", "status": "stated", "evidence": [m.group(0)]}
    else:
        m = (re.search(r"\b(?:around|about|approx\.?|runt|omkring|cirka|ca\.?)\s*(?:kl\.?\s*)?(\d{1,2})(?:\s?(am|pm))?\b", n, FLAGS)
             or re.search(r"\b(\d{1,2})\s?(am|pm)\b", n, FLAGS))
        if m:
            h = int(m.group(1))
            if m.group(2):
                h = h % 12 + (12 if m.group(2).lower() == "pm" else 0)
            F["time"] = {"value": f"{h:02d}:00", "status": "inferred", "evidence": [m.group(0).strip()],
                         "reason": "Ungefärlig tid – ange exakt tid om du vet den" if sv
                         else "Approximate time – add the exact time if you know it"}

    # date
    m = re.search(r"\b(\d{4}-\d{2}-\d{2})\b", n)
    if m:
        F["date"] = {"value": m.group(1), "status": "stated", "evidence": [m.group(0)]}
    else:
        F["date"] = {"value": date.today().isoformat(), "status": "inferred",
                     "reason": "Står inte i anteckningarna – antar dagens datum (passets datum)" if sv
                     else "Not in the notes – assumed today's date (shift date)"}

    # location
    locs: list[str] = []
    for x in re.finditer(LOCATION, n, FLAGS):
        s = x.group(0).strip()
        if s not in locs:
            locs.append(s)
    if locs:
        value = cap(locs[0]) + (f" ({', '.join(locs[1:])})" if len(locs) > 1 else "")
        F["location"] = {"value": value, "status": "stated", "evidence": locs}

    # incident type
    hits = []
    for pattern, en, svl in TYPES:
        x = re.search(pattern, n, FLAGS)
        if x:
            hits.append((svl if sv else en, x.group(0)))
    if hits:
        h = hits[:2]
        F["incident_type"] = {
            "value": " + ".join(label for label, _ in h), "status": "inferred", "evidence": [ev for _, ev in h],
            "reason": ("Tolkat från orden " if sv else "Interpreted from the words ") + ", ".join(f'"{ev}"' for _, ev in h)}

    # description
    F["description"] = {"value": ". ".join(cap(s) for s in sentences(n)) + ".", "status": "inferred",
                        "reason": "Omskrivet från dina anteckningar – kontrollera att inget lagts till eller fallit bort" if sv
                        else "Rewritten from your notes – check that nothing was added or lost"}

    # persons
    m = re.search(r"\b(nobody|no one|no-one|ingen|inga personer|inga obehöriga)\b", n, FLAGS)
    if m:
        F["persons"] = {"value": "Inga personer påträffades" if sv else "No persons found on site",
                        "status": "stated", "evidence": [m.group(0)]}
    else:
        p = segs_matching(n, r"\b(\d+\s+)?(man|men|woman|women|person|persons|people|guy|kille|kvinna|kvinnor|personer|ungdomar|youths?|customer|kund)\b")
        if p:
            F["persons"] = {"value": "; ".join(cap(s) for s in p), "status": "stated", "evidence": p}

    # actions / notified / follow-up
    act = segs_matching(n, r"\b(closed|close|shut|locked|lock|checked|check|called|phoned|contacted|reset|asked|escorted|removed|patrolled|secured|stängde|stängt|låste|låst|kontrollerade|kollade|ringde|kontaktade|återställde|avvisade|bad|rond|säkrade)\b")
    if act:
        F["actions"] = {"value": "; ".join(cap(s) for s in act), "status": "stated", "evidence": act}
    nt = segs_matching(n, r"\b(police|polis\w*|112|alarm cent\w*|larmcentral\w*|client|customer|kund\w*|manager|chef\w*|SOS)\b")
    if nt:
        F["notified"] = {"value": "; ".join(cap(s) for s in nt), "status": "stated", "evidence": nt}
    fu = segs_matching(n, r"\b(follow[- ]?up|repair\w*|needs?|fix\w*|uppfölj\w*|repar\w*|behöver|åtgärd\w*)\b")
    if fu:
        F["follow_up"] = {"value": "; ".join(cap(s) for s in fu), "status": "stated", "evidence": fu}

    return {"fields": F, "questions": [], "lang": "sv" if sv else "en"}
