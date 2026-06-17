# Render Syntax Fix

Fixed Render crash:

```text
SyntaxError: f-string expression part cannot include a backslash
```

Cause:
`services/legacy_runtime.py` used escaped quotes inside an f-string expression:

```python
{controls or '<span class=\"muted\">-</span>'}
```

Python does not allow backslashes inside f-string expression parts. The fallback HTML is now stored in a variable before the f-string:

```python
no_controls_html = '<span class="muted">-</span>'
...
{controls or no_controls_html}
```

Validation performed:

```bash
python -m compileall -q .
python -c "import main"
```

Smoke-tested routes locally:

- `/` -> 200
- `/ping` -> 200
- `/readyz` -> 200
- `/admin/login` -> 200
