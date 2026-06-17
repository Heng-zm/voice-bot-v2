# Admin login Render fix

## Problem
`GET /admin` redirected to `/admin/login` correctly, but after submitting the login form the app could fail with a server error.

## Root cause
The FastAPI compatibility layer uses Starlette sessions, which are plain dictionaries. The legacy Flask-style login code called:

```python
session.permanent = True
```

Calling `setattr()` on a dict raises:

```text
AttributeError: dict object has no attribute permanent
```

## Fix
`_LocalProxy.__setattr__()` now maps attribute writes to dictionary keys when the proxied object is a dict. This keeps Flask-style `session.permanent` compatible with Starlette sessions.

## Verified
Smoke test result:

```text
GET  /admin              -> 302 /admin/login?next=%2Fadmin
GET  /admin/login        -> 200
POST /admin/login        -> 302 /admin
GET  /admin after login  -> 200
```

## Required Render env vars

```env
TELEGRAM_BOT_TOKEN=your_bot_token
ADMIN_IDS=your_telegram_id
ADMIN_WEB_PASSWORD=your_dashboard_password
WEB_SECRET_KEY=random_long_secret
WEB_TRUST_PROXY=true
WEB_COOKIE_SECURE=true
WEB_COOKIE_SAMESITE=lax
```
