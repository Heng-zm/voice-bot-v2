"""General helper functions for logging, JSON, and subprocess utilities."""

from __future__ import annotations

from typing import Any

from services import legacy_runtime as legacy


json_loads_fast = legacy._json_loads_fast
json_dumps_fast = legacy._json_dumps_fast
fmt_local_dt = legacy._fmt_local_dt
local_now = legacy._local_now
safe_send = legacy.safe_send if hasattr(legacy, "safe_send") else None


def env_bool(name: str, default: bool = False) -> bool:
    return legacy._env_bool(name, default)


def env_int(name: str, default: int, *, minimum: int | None = None, maximum: int | None = None) -> int:
    return legacy._env_int(name, default, minimum=minimum, maximum=maximum)


def env_float(name: str, default: float, *, minimum: float | None = None, maximum: float | None = None) -> float:
    return legacy._env_float(name, default, minimum=minimum, maximum=maximum)


def json_response(obj: Any):
    return legacy.jsonify(obj)
