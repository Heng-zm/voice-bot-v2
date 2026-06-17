# Render Python 3.11 f-string syntax fix

Render was running Python 3.11, which rejects backslashes inside f-string expression sections.

Fixed:

- `services/legacy_runtime.py` around user detail history rendering.
- Replaced inline HTML fallback inside the f-string expression with a safe variable:
  - before: `{content or '<span class=\"muted\">empty</span>'}`
  - after: `{content or empty_history_html}`

Validation performed:

- `python -m compileall -q .`
- `python -c "import main"`
- Smoke-tested `/`, `/ping`, `/readyz`, `/admin/login` with Starlette TestClient.
- Ran a custom scanner to detect remaining backslashes inside f-string replacement expressions.

Note: Local validation used the sandbox Python version, but the custom scanner specifically targets the Python 3.11 incompatibility that caused this Render crash.
