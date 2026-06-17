# my_project modular layout

This is a safe first-step modularization of the uploaded production `main.py`.

## Structure

```text
my_project/
├── main.py
├── config.py
├── routes/
│   ├── __init__.py
│   ├── admin.py
│   └── bot.py
├── services/
│   ├── __init__.py
│   ├── legacy_runtime.py
│   ├── tts_service.py
│   ├── ai_service.py
│   └── db_service.py
├── utils/
│   ├── __init__.py
│   └── helpers.py
├── templates/
│   └── dashboard.html
└── requirements.txt
```

## Why `services/legacy_runtime.py` exists

The original file is large and has many shared globals between FastAPI routes,
Telegram handlers, Supabase, Redis, TTS, AI, and scheduled jobs.  Moving every
function at once can break production behavior.  So this package preserves the
current working runtime in `services/legacy_runtime.py`, then exposes smaller
facade modules (`tts_service.py`, `ai_service.py`, `db_service.py`) for gradual
cleanup.

## Run locally

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt
python main.py
```

or:

```bash
uvicorn main:app --host 0.0.0.0 --port 8080
```

## Render start command

For the full bot + FastAPI runtime:

```bash
python main.py
```

For web-only ASGI testing:

```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```


## Latest bug-fix pass

See `BUGFIX_REPORT.md` for the latest import-safety, PTB lifecycle, webhook validation, admin coroutine, and config fallback fixes.
# voice-bot-v2
