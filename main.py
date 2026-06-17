"""Application entry point.

Run locally:
    python main.py

Run with ASGI server:
    uvicorn main:app --host 0.0.0.0 --port ${PORT:-8080}

This file keeps the entry point small.  The current production bot/dashboard
runtime is preserved in services.legacy_runtime while routes/services are ready
for gradual extraction into smaller modules.
"""

from __future__ import annotations

from config import settings
from routes import admin, bot
from services import legacy_runtime


app = legacy_runtime.app


def create_app():
    """Return the FastAPI app instance.

    The legacy runtime registers existing routes during import.  The route
    modules below are no-op compatibility hooks today and are the right place
    to move endpoints during the next cleanup phase.
    """
    admin.register_routes(app)
    bot.register_routes(app)
    return app


# Make `uvicorn main:app` and Render ASGI deployments work.
app = create_app()


def main() -> None:
    """Start the full bot + FastAPI runtime."""
    legacy_runtime.main()


if __name__ == "__main__":
    main()
