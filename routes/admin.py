"""Admin dashboard routes.

Current status:
    Existing /admin routes are registered by services.legacy_runtime during
    import.  Keep this module as the target for gradually moving admin pages
    out of the legacy runtime without changing main.py again.
"""

from __future__ import annotations

from fastapi import FastAPI


def register_routes(app: FastAPI) -> None:
    """Register admin routes.

    No-op for now because legacy_runtime already owns the current dashboard
    endpoints (/admin, /admin/users, /admin/settings, /admin/runtime, etc.).
    """
    return None
