"""Supabase/Redis service facade."""

from __future__ import annotations

from typing import Any, Callable

from . import legacy_runtime as legacy


async def db_call(name: str, factory: Callable[[], Any], *, default: Any = None, attempts: int = 3, timeout: float = 8.0, critical: bool = False) -> Any:
    return await legacy.db_call(name, factory, default=default, attempts=attempts, timeout=timeout, critical=critical)


def db_call_sync(name: str, factory: Callable[[], Any], *, default: Any = None, attempts: int = 3, critical: bool = False) -> Any:
    return legacy.db_call_sync(name, factory, default=default, attempts=attempts, critical=critical)


async def redis_call(name: str, factory: Callable[[], Any], *, default: Any = None, attempts: int = 2, timeout: float = 3.0, critical: bool = False) -> Any:
    return await legacy.redis_call(name, factory, default=default, attempts=attempts, timeout=timeout, critical=critical)


def redis_call_sync(name: str, factory: Callable[[], Any], *, default: Any = None, attempts: int = 2, critical: bool = False) -> Any:
    return legacy.redis_call_sync(name, factory, default=default, attempts=attempts, critical=critical)


def user_exists(user_id: int) -> bool:
    return legacy.user_exists_in_db(user_id)


def user_detail(user_id: int) -> dict:
    return legacy.db_user_detail(user_id)


def history_fetch(user_id: int, limit: int = 30) -> list[dict]:
    return legacy.db_user_history_fetch(user_id, limit)


def bot_settings_fetch_all() -> tuple[dict[str, str], dict]:
    return legacy.db_bot_settings_fetch_all()
