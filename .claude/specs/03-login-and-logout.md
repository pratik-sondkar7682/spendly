# Spec: Login and Logout

## Overview
Wire up the login form so registered users can authenticate, and implement logout to end sessions. Flask's built-in `session` stores the logged-in user's identity. The navbar updates to show the user's name and a logout link when authenticated. A simple dashboard page serves as the post-login landing.

## Depends on
- Step 1 (Database Setup) — users table with password_hash column
- Step 2 (Registration) — ability to create accounts to test login

## Routes
- `POST /login` — validate credentials, create session, redirect to `/dashboard` — public
- `GET /login` — already exists, update to accept POST — public
- `GET /logout` — clear session, flash confirmation, redirect to `/landing` — logged-in only
- `GET /dashboard` — welcome page for authenticated users — logged-in only

## Database changes
No database changes. The `users` table already has `email` and `password_hash` for authentication.

## Templates
- **Create:** `templates/dashboard.html` — simple welcome page showing user's name, extends `base.html`
- **Modify:** `templates/login.html` — preserve email value on failed login attempt, add `url_for` for form action
- **Modify:** `templates/base.html` — conditional navbar: show "Sign in / Get started" when logged out, show user name and "Sign out" when logged in

## Files to change
- **`app.py`**
  - Add `session` to Flask imports
  - Add `check_password_hash` to werkzeug imports
  - Update `/login` route: accept `GET` and `POST` methods
  - POST handler: look up user by email, verify password with `check_password_hash`, set `session['user_id']` and `session['user_name']`, redirect to `/dashboard`
  - On invalid credentials: re-render login.html with error and submitted email
  - Replace `/logout` placeholder: clear session with `session.clear()`, flash message, redirect to landing
  - Add `/dashboard` route: read `session['user_id']`, if not set redirect to login, otherwise render dashboard
  - Add a `login_required` helper (decorator or inline check) to protect `/dashboard` and future routes

- **`templates/base.html`**
  - Navbar: check `session.get('user_name')` to conditionally render logged-in vs logged-out links
  - Logged-in state: show user name and "Sign out" link pointing to `url_for('logout')`
  - Logged-out state: keep current "Sign in" and "Get started" links

- **`templates/login.html`**
  - Change form action from `/login` to `{{ url_for('login') }}`
  - Add `value="{{ email }}"` on the email input to preserve on error

- **`templates/dashboard.html`** (new)
  - Extends `base.html`
  - Shows a welcome heading with user's name
  - Placeholder content — full expense dashboard comes in later steps

## Files to create
- `templates/dashboard.html`

## New dependencies
No new dependencies. `werkzeug.security.check_password_hash` is already available.

## Rules for implementation
- No SQLAlchemy or ORMs — use raw `sqlite3` via `get_db()`
- Parameterised queries only — never interpolate user input into SQL
- Passwords verified with `werkzeug.security.check_password_hash`
- Use CSS variables from `static/css/style.css` — never hardcode hex colour values
- All templates extend `base.html`
- Use `url_for()` for all internal links, form actions, and redirects
- Use Flask `session` for authentication state — store `user_id` and `user_name`
- Use a generic error message for failed login ("Invalid email or password") — do not reveal whether the email exists
- Always close the database connection after use (use `try/finally`)
- Redirect already-logged-in users away from `/login` and `/register` to `/dashboard`
- `session.clear()` on logout — do not selectively delete keys
- Navbar must work correctly on every page, not just dashboard

## Definition of done
- [ ] Submitting the login form with valid credentials creates a session and redirects to `/dashboard`
- [ ] Dashboard displays the logged-in user's name
- [ ] Submitting with wrong password shows "Invalid email or password" error
- [ ] Submitting with non-existent email shows the same generic error (no email enumeration)
- [ ] Email field is preserved in the form after a failed login attempt
- [ ] Clicking "Sign out" clears the session and redirects to the landing page with a flash message
- [ ] Navbar shows user name and "Sign out" when logged in
- [ ] Navbar shows "Sign in" and "Get started" when logged out
- [ ] Visiting `/dashboard` while logged out redirects to `/login`
- [ ] Visiting `/login` while logged in redirects to `/dashboard`
- [ ] All existing routes and pages continue to work without regression
