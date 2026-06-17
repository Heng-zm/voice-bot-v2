"""Central application configuration.

Keep environment parsing here so routes and services do not read os.environ
all over the codebase.  The legacy runtime still has its original settings for
backward compatibility; new modules should import `settings` from this file.
"""

from __future__ import annotations

import os
from functools import lru_cache
from typing import Optional

try:
    from dotenv import load_dotenv
except Exception:  # pragma: no cover - optional dependency fallback
    def load_dotenv(*args, **kwargs):
        return False

try:
    from pydantic_settings import BaseSettings, SettingsConfigDict
except Exception:  # pragma: no cover - keeps local minimal installs bootable
    BaseSettings = None  # type: ignore[assignment]
    SettingsConfigDict = dict  # type: ignore[assignment]


load_dotenv()


def _coerce_env_value(raw: str, default):
    """Small fallback parser used when pydantic-settings is unavailable."""
    if isinstance(default, bool):
        return raw.strip().lower() in {"1", "true", "yes", "on", "y"}
    if isinstance(default, int) and not isinstance(default, bool):
        try:
            return int(raw.strip())
        except Exception:
            return default
    if default is None:
        value = raw.strip()
        return value or None
    return raw


_BaseSettings = BaseSettings if BaseSettings is not None else object


class Settings(_BaseSettings):
    if BaseSettings is not None:
        model_config = SettingsConfigDict(env_file=".env", extra="ignore", case_sensitive=False)

    def __init__(self, **values):
        if BaseSettings is not None:
            super().__init__(**values)
            return
        # Fallback mode: class defaults + environment overrides.
        annotations = getattr(type(self), "__annotations__", {})
        for name in annotations:
            default = values.get(name, getattr(type(self), name, ""))
            raw = os.environ.get(name)
            setattr(self, name, _coerce_env_value(raw, default) if raw is not None else default)

    # Server
    PORT: int = 8080
    RENDER: bool = False
    RENDER_EXTERNAL_URL: str = ""
    WEB_TRUST_PROXY: bool = False

    # Web admin/session
    FLASK_SECRET_KEY: str = ""
    WEB_SECRET_KEY: str = ""
    WEB_ADMIN_PASSWORD: str = ""
    ADMIN_WEB_PASSWORD: str = ""
    WEB_SESSION_COOKIE_NAME: str = "bot_admin_session"
    WEB_COOKIE_SAMESITE: str = "lax"
    WEB_COOKIE_SECURE: bool = False
    WEB_ADMIN_SESSION_DAYS: int = 14
    WEB_MAX_CONTENT_LENGTH: int = 64 * 1024 * 1024

    # Telegram
    TELEGRAM_BOT_TOKEN: str = ""
    ADMIN_IDS: str = ""
    BOT_MODE: str = "POLLING"
    TELEGRAM_WEBHOOK_URL: Optional[str] = None
    TELEGRAM_WEBHOOK_SECRET_TOKEN: Optional[str] = None
    TELEGRAM_CONCURRENT_UPDATES: int = 8
    TELEGRAM_CONNECTION_POOL_SIZE: int = 24

    # AI / OCR / TTS
    AI_PROVIDER: str = "gemini"
    AI_API_KEY: str = ""
    GEMINI_API_KEY: str = ""
    GEMINI_MODEL: str = "gemini-2.0-flash"
    HF_TOKEN: str = ""
    HF_MODEL: str = ""
    OCR_PROVIDER: str = "gemini"
    TTS_PROVIDER: str = "edge"
    KHMER_TTS_PROVIDER: str = "edge"
    HF_TTS_SPACE: str = ""
    HF_TTS_API_NAME: str = ""
    DEFAULT_TTS_MODEL: str = "auto"

    # Supabase / Redis
    SUPABASE_URL: str = ""
    SUPABASE_KEY: str = ""
    SUPABASE_SERVICE_ROLE_KEY: str = ""
    REDIS_URL: str = ""
    REDIS_MAX_CONNECTIONS: int = 100
    CACHE_ASIDE_DEFAULT_TTL_S: int = 3600

    # Runtime limits
    MAX_CONCURRENT_TTS_USERS: int = 6
    MAX_CONCURRENT_AI: int = 3
    MAX_CONCURRENT_GEMINI: int = 3
    MAX_CONCURRENT_BROADCAST: int = 3
    HTTP_MAX_CONNECTIONS: int = 100
    HTTP_MAX_KEEPALIVE_CONNECTIONS: int = 20
    USER_RATE_LIMIT_PER_SECOND: int = 3
    API_RATE_LIMIT_PER_SECOND: int = 20

    # Local display time
    APP_TIMEZONE: str = "Asia/Phnom_Penh"
    APP_TIMEZONE_ALIAS: str = "ICT"
    APP_TIMEZONE_UTC_LABEL: str = "UTC+7"


def _fallback_settings() -> Settings:
    class FallbackSettings:
        def __getattr__(self, name: str):
            return os.environ.get(name, "")
    return FallbackSettings()  # type: ignore[return-value]


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    try:
        return Settings()  # type: ignore[call-arg]
    except Exception:
        return _fallback_settings()


settings = get_settings()
