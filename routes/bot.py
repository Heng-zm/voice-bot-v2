"""Telegram webhook routes.

Current status:
    Existing webhook endpoints are registered by services.legacy_runtime:
    - POST /tg-webhook-{secret_token}
    - POST /telegram-webhook
"""

from __future__ import annotations

from fastapi import FastAPI


def register_routes(app: FastAPI) -> None:
    """Register bot/webhook routes.

    No-op for now because legacy_runtime already registers the production
    Telegram webhook routes.
    """
    return None
