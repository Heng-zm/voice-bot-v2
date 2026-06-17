# Deploy to Render

## Recommended first deploy

Use a Render Web Service.

- Runtime: Python
- Build command: `pip install -r requirements.txt`
- Start command: `python main.py`
- Health check path: `/readyz`

This project starts both FastAPI and the Telegram bot from `python main.py`.
Do not use `uvicorn main:app ...` for the full bot runtime, because that starts only the web app and skips the Telegram bot loop.

## Required environment variables

```env
TELEGRAM_BOT_TOKEN=your_bot_token
ADMIN_IDS=your_telegram_id
BOT_MODE=POLLING
```

`BOT_MODE=POLLING` is easiest for the first Render deploy on one instance.
After the service is live, you can switch to webhook mode:

```env
BOT_MODE=WEBHOOK
TELEGRAM_WEBHOOK_URL=https://your-service-name.onrender.com
TELEGRAM_WEBHOOK_SECRET_TOKEN=long-random-secret
```

Then redeploy. The app will call Telegram `setWebhook` during startup.

## Render Blueprint

A ready `render.yaml` is included. It intentionally uses `BOT_MODE=POLLING` so the first deploy does not fail before you know the final `onrender.com` URL.

## Python version

`.python-version` and `PYTHON_VERSION=3.11.11` are included because newer Render default Python versions can break older binary dependencies.

## Check after deploy

Open these URLs:

```text
https://your-service.onrender.com/
https://your-service.onrender.com/ping
https://your-service.onrender.com/readyz
```

`/readyz` should return JSON with `ok: true`.
