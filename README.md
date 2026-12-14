# Incident Report Assistant

**Author:** Mostafa Aldiab

MAI602 Human-AI Interaction – group project (University West).

A security guard types or dictates short field notes. An AI (by default a local Ollama model) drafts a structured
incident report. Every field shows where it came from (from notes / AI guess / missing),
the AI asks for missing information, and the guard must accept, edit or reject each field
before the report is final. The UI works in English and Swedish, and the AI answers in the
language of the notes.

## Project structure

```
project/
├── backend/              Python server (FastAPI)
│   ├── main.py           entry point – all /api routes + serves the frontend
│   ├── extractor.py      chooses AI or demo, cleans the AI output
│   ├── ai_providers.py   calls the AI (Gemini, Ollama, Groq or Claude)
│   ├── list_models.py    lists model names your key can use
│   ├── prompts.py        the AI instructions (the "AI component")
│   ├── demo_extractor.py offline rule-based fallback
│   ├── storage.py        saves test sessions + CSV summary
│   └── schemas.py        data models
├── frontend/         what the user sees (plain HTML/CSS/JS, no build step)
│   ├── index.html
│   ├── styles.css
│   ├── app.js
│   ├── manifest.webmanifest + sw.js + icons/   installable phone app (PWA)
├── tests/            automated tests (pytest)
├── data/sessions/    test-session logs for the evaluation (not in Git)
├── .env.example      template for secrets – copy to .env
└── requirements.txt  Python packages
```

## Requirements

- Python 3.11 or newer – https://www.python.org/downloads/ (tick "Add Python to PATH")
- VS Code with the Python extension
- Git (optional, for sharing with the group)
- No Docker needed.

## Setup (Windows, PowerShell in VS Code)

```powershell
cd "E:\AI&Autmation_Master\year 2\Human-AI interaction MAI602\project"
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```

If `Activate.ps1` is blocked, run once:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

## Run

```powershell
uvicorn backend.main:app --reload
```

Open http://localhost:8000 in Chrome or Edge.
Check the server: http://localhost:8000/api/health

## Phones (Android + iPhone)

The app is a PWA: it runs in the phone's browser and can be installed on the home screen
like a normal app. One code base for Android and iOS – no app store needed.

**A. Same Wi-Fi (quick look, no voice button, no install):**

```powershell
uvicorn backend.main:app --reload --host 0.0.0.0
ipconfig            # find "IPv4 Address", e.g. 192.168.1.23
```

On the phone (same Wi-Fi) open `http://192.168.1.23:8000`.
Allow Python through the Windows firewall if Windows asks.
Dictation still works via the microphone on the phone keyboard.

**B. HTTPS link (full app: install + voice button) – for user tests:**

Install cloudflared once: `winget install --id Cloudflare.cloudflared`
Start the server as usual, then in a second terminal:

```powershell
cloudflared tunnel --url http://localhost:8000
```

It prints a link like `https://something.trycloudflare.com` – open it on any phone.
Sessions are still saved on your laptop in `data/sessions/`.

**Install on the home screen:**
- Android (Chrome): menu ⋮ → *Install app* / *Add to Home screen*
- iPhone (Safari): Share button → *Add to Home Screen*

**C. Always online for the January demo (optional):** push to GitHub and deploy with
`render.yaml` on render.com (free). Note: the free plan wipes `data/sessions/` on restart –
download the CSV after each test day.

When you change frontend files, bump `VERSION` in `frontend/sw.js` so phones load the new version.

## Real AI (free options)

Pick the AI in `.env` with `AI_PROVIDER`:

| AI_PROVIDER | Cost | Key | Note |
|---|---|---|---|
| `gemini` | free tier | https://aistudio.google.com → Get API key | Free tier data may be used by Google: fictitious test data only |
| `groq` | free tier | https://console.groq.com/keys | Very fast, open models |
| `ollama` | free, local | none – install https://ollama.com, then `ollama pull qwen2.5:3b` | Data never leaves the computer. Small model, runs on a normal laptop (about 2 GB). Fast hybrid mode: about 10 s per report (see below) |
| `anthropic` | paid credits | https://console.anthropic.com | Claude |

1. Put the key in `.env`, e.g. `GEMINI_API_KEY=...`
2. List the model names your key can use and copy one into `.env` (e.g. `GEMINI_MODEL=...`):

```powershell
python -m backend.list_models
```

3. Restart the server (Ctrl+C, then start again – `--reload` does not re-read `.env`).

The badge top right shows "Real AI" when it works. Without a key, or if the AI call fails,
the app falls back to the offline demo and shows a red box with the reason.

### Ollama: fast hybrid mode

On a laptop without a graphics card the local model writes about 11 words-pieces (tokens) per second, so the full
answer took about 65 s. With Ollama the app therefore splits the work (since 2026-12-14):

| Field | Filled by |
|---|---|
| time, date, persons, actions, notified, follow-up | the app's rule check (marked "found by the app's rule check") |
| incident type, location | the rule check when it finds a keyword; otherwise the AI (type from a fixed list, place only if copied from the notes) |
| description | the AI (always shown as "AI guess") |

The model stays loaded for 30 minutes and is loaded when the server starts, so even the first report is fast.
Gemini, Groq and Claude still fill every field themselves.

## Evaluation data

- Set the participant ID (P01, P02 …) under ⚙ before each test.
- Every finished report is saved in `data/sessions/` as one JSON file.
- One row per session for Excel: http://localhost:8000/api/sessions/summary.csv
- Never use real names or real incidents.

## API

| Method | Path | What |
|---|---|---|
| GET | /api/health | server is running |
| GET | /api/config | is real AI available, which model |
| POST | /api/extract | `{notes, mode}` → report draft |
| POST | /api/sessions | save a finished session |
| GET | /api/sessions | list saved sessions |
| GET | /api/sessions/summary.csv | CSV summary |

Interactive API docs: http://localhost:8000/docs

## Test

```powershell
pytest
```

## Roadmap

1. [x] Project skeleton, server, frontend served locally
2. [x] AI endpoint `/api/extract` (AI called from the backend – Ollama locally, or Gemini/Groq/Claude)
3. [x] Frontend talks to the backend instead of calling the API from the browser
4. [x] Session logs saved on the server for the evaluation
5. [x] Tests for the extractor and the endpoints (`pytest`)
6. [x] Works on Android and iPhone (installable PWA)
7. [ ] Iterations based on user tests
