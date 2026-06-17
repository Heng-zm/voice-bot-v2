# Bug Fix & Performance Report

## Fixed

1. **Import crash when optional dependencies are missing**
   - `edge_tts`, `gradio_client`, `python-dotenv`, and `python-telegram-bot` are now guarded with clear warnings.
   - The FastAPI dashboard can import and serve health routes even before all bot/TTS dependencies are installed.

2. **Edge TTS runtime safety**
   - `_edge_tts_stream_once()` now raises a clear setup error when `edge-tts` is missing instead of crashing with `NameError`/`AttributeError`.

3. **python-telegram-bot double initialization risk**
   - Removed the extra `await app.initialize()` inside `async with app:`.
   - PTB's application context manager already initializes the app; double initialization can break on some PTB versions.

4. **Webhook request body validation**
   - Negative or invalid `Content-Length` headers are now rejected cleanly.

5. **Admin coroutine execution optimization**
   - `_run_admin_coro_sync()` now reuses the main runtime loop when available.
   - In ASGI-only/admin tests, it uses the shared resolver loop instead of creating a new event loop per admin action.

6. **Config fallback bug**
   - `config.py` now reads environment variables even when `pydantic-settings` is not installed.
   - Boolean and integer values are coerced safely in fallback mode.

## Verified

Commands run successfully:

```bash
python -m compileall -q .
```

Smoke-tested FastAPI routes with `TestClient`:

```text
/       -> 200
/ping   -> 200
/readyz -> 200
```

## Recommended Render Start Command

Full bot + FastAPI runtime:

```bash
python main.py
```

ASGI/web-only test:

```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```
