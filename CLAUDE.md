# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Spendly** — a Flask-based expense tracker web app. Currently in early development with landing/auth pages built and expense CRUD routes stubbed out as placeholders.

## Commands

```bash
# Setup
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run dev server (port 5001)
python app.py

# Tests
pytest
pytest path/to/test_file.py          # single file
pytest path/to/test_file.py::test_fn # single test
```

## Architecture

- **`app.py`** — Single-file Flask app. All routes defined here. Runs on port 5001 with debug mode.
- **`database/db.py`** — Database module (stub). Expected to provide `get_db()`, `init_db()`, `seed_db()` for SQLite (`expense_tracker.db`).
- **`templates/`** — Jinja2 templates. `base.html` is the shared layout; all pages extend it. `landing.html` is the marketing/home page with its own stylesheet.
- **`static/css/style.css`** — Main app stylesheet (shared theme).
- **`static/css/landing.css`** — Landing page specific styles.
- **`static/js/main.js`** — Client-side JS (currently a stub).

## Key Details

- Templates use `url_for()` for all internal links and static assets.
- Landing page has a YouTube video modal triggered by "See How It Works".
- Legal pages (terms, privacy) exist at `/terms` and `/privacy` with links in the footer.
- Placeholder routes exist for: `/logout`, `/profile`, `/expenses/add`, `/expenses/<id>/edit`, `/expenses/<id>/delete`.
- Python 3.13, Flask 3.1.x, pytest for testing.
