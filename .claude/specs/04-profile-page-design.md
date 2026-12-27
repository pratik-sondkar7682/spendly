# Spec: Profile Page Design

## Overview
The profile page lets logged-in users view and edit their account details (name, email, password). It replaces the current placeholder stub at `/profile` with a fully functional page that reads from and writes to the `users` table. This is Step 04 in the Spendly roadmap — the first page where users manage their own data outside of auth flows.

## Depends on
- Step 01 — Database Setup (users table must exist)
- Step 02 — Registration (user accounts must be creatable)
- Step 03 — Login and Logout (session must be active to access profile)

## Routes
- `GET /profile` — render profile page with current user data — logged-in only
- `POST /profile` — update name and/or email — logged-in only
- `POST /profile/password` — change password (requires current password) — logged-in only

## Database changes
No database changes. The existing `users` table (id, name, email, password_hash, created_at) already has all needed columns.

## Templates
- **Create:** `templates/profile.html` — profile page with two forms (details + password change)
- **Modify:** `templates/base.html` — ensure navbar "Profile" link points to `/profile` (verify current state)

## Files to change
- `app.py` — replace `/profile` stub with GET/POST handlers; add `/profile/password` route
- `templates/base.html` — update profile link in navbar if needed

## Files to create
- `templates/profile.html` — profile page template

## New dependencies
No new dependencies.

## Rules for implementation
- No SQLAlchemy or ORMs — raw sqlite3 only
- Parameterised queries only — no string interpolation in SQL
- Passwords hashed with `werkzeug.security.generate_password_hash` / `check_password_hash`
- Use CSS variables from `static/css/style.css` — never hardcode hex values
- All templates extend `base.html`
- Profile page must be protected with `@login_required`
- Email uniqueness must be enforced — reject update if new email already belongs to another user
- Email format must be validated with the same regex used in registration
- Current password must be verified before allowing password change
- After updating name, update `session['user_name']` to reflect the change immediately
- Flash messages for success/error feedback (same pattern as registration)
- All monetary values displayed in INR (₹)

## Definition of done
- [ ] `GET /profile` renders profile page showing current user's name, email, and account creation date
- [ ] `POST /profile` updates name and/or email in database when valid
- [ ] Duplicate email rejected with error message when updating to an email already used by another user
- [ ] Invalid email format rejected with error message
- [ ] `POST /profile/password` changes password when current password is correct and new password meets requirements
- [ ] Wrong current password rejected with error message
- [ ] New password must be at least 8 characters (same rule as registration)
- [ ] Session `user_name` updated immediately after name change
- [ ] Profile page only accessible when logged in — redirects to `/login` otherwise
- [ ] Navbar profile link navigates to `/profile` correctly
- [ ] Flash messages display for all success and error states
- [ ] Profile page extends `base.html` and uses CSS variables for all styling
