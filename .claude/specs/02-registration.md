# Spec: Registration

## Overview
Wire up the registration form so new users can create accounts. The register.html template and users table already exist — this step adds the POST handler in app.py that validates input, hashes the password, inserts the row, and redirects to login. Flash messages provide user feedback.

## Depends on
- Step 1 (Database Setup) — users table must exist with columns: id, name, email (UNIQUE), password_hash, created_at.

## Routes
- `POST /register` — validate form fields, create user, redirect to `/login` — public
- `GET /register` — already exists, no changes needed to the route decorator beyond adding POST to methods

## Database changes
No database changes. The `users` table already has the required schema.

## Templates
- **Modify:** `templates/register.html`
  - Add flash message rendering (success/error categories)
  - Preserve form field values on validation failure (name, email — never password)
  - Keep existing `{% if error %}` block or replace with flash-based messaging

## Files to change
- **`app.py`**
  - Add `request`, `redirect`, `url_for`, `flash` to Flask imports
  - Set `app.secret_key` (required for flash messages / sessions)
  - Update `/register` route: accept `GET` and `POST` methods
  - POST handler: validate name, email, password (min 8 chars), check duplicate email, hash password with werkzeug, insert into users table, flash success, redirect to login
  - On validation error: re-render register.html with error message and submitted values

- **`templates/register.html`**
  - Add `get_flashed_messages()` rendering for feedback
  - Populate `value="{{ name }}"` and `value="{{ email }}"` on inputs to preserve data on error
  - Keep existing form structure and CSS classes unchanged

- **`database/db.py`**
  - No changes required. `get_db()` already returns a connection with row_factory and FK enforcement.

## Files to create
No new files.

## New dependencies
No new dependencies. `werkzeug` (already installed) provides `generate_password_hash`.

## Rules for implementation
- No SQLAlchemy or ORMs — use raw `sqlite3` via `get_db()`
- Parameterised queries only — never interpolate user input into SQL
- Hash passwords with `werkzeug.security.generate_password_hash`
- Use CSS variables from `static/css/style.css` — never hardcode hex colour values
- All templates extend `base.html`
- Use `url_for()` for all internal links and redirects
- Strip and validate all form inputs server-side before database operations
- Validate email format server-side using a regex check (must contain `@` and a domain with a dot)
- Catch `sqlite3.IntegrityError` on duplicate email instead of a separate SELECT query
- Flash messages use categories: `"error"` for failures, `"success"` for account creation
- Password minimum length: 8 characters (matches placeholder text)
- Registration form must include a "Confirm password" field; submission rejected if passwords do not match
- After successful registration, redirect to `/login` — do NOT auto-login

## Definition of done
- [ ] Submitting the registration form with valid name, email, and password (8+ chars) creates a new row in the `users` table
- [ ] After successful registration, user is redirected to `/login` with a success flash message
- [ ] Submitting with a duplicate email shows an error message and preserves the name and email in the form
- [ ] Submitting with password shorter than 8 characters shows a validation error
- [ ] Submitting with empty name or email shows a validation error
- [ ] Submitting with an invalid email format (no @ or domain) shows a validation error
- [ ] Submitting with mismatched password and confirm password shows a validation error
- [ ] Password is stored as a werkzeug hash, never plaintext
- [ ] The registration page still renders correctly on GET (`/register`)
- [ ] All existing routes and pages continue to work without regression
