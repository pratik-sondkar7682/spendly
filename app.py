import re
import sqlite3
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from database.db import get_db, init_db, seed_db

app = Flask(__name__)
app.secret_key = "dev-secret-key-change-in-production"

with app.app_context():
    init_db()
    seed_db()


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            flash("Please sign in to continue.", "error")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated


# ------------------------------------------------------------------ #
# Routes                                                              #
# ------------------------------------------------------------------ #

@app.route("/")
def landing():
    return render_template("landing.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if session.get('user_id'):
        return redirect(url_for('dashboard'))

    if request.method == "GET":
        return render_template("register.html")

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    password = request.form.get("password", "")
    confirm_password = request.form.get("confirm_password", "")

    if not name:
        return render_template("register.html", error="Name is required.", name=name, email=email)

    if not email:
        return render_template("register.html", error="Email is required.", name=name, email=email)

    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
        return render_template("register.html", error="Please enter a valid email address.", name=name, email=email)

    if len(password) < 8:
        return render_template("register.html", error="Password must be at least 8 characters.", name=name, email=email)

    if password != confirm_password:
        return render_template("register.html", error="Passwords do not match.", name=name, email=email)

    password_hash = generate_password_hash(password)
    db = get_db()
    try:
        db.execute(
            "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
            (name, email, password_hash),
        )
        db.commit()
    except sqlite3.IntegrityError:
        return render_template("register.html", error="An account with that email already exists.", name=name, email=email)
    finally:
        db.close()

    flash("Account created successfully! Please sign in.", "success")
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if session.get('user_id'):
        return redirect(url_for('dashboard'))

    if request.method == "GET":
        return render_template("login.html")

    email = request.form.get("email", "").strip()
    password = request.form.get("password", "")

    db = get_db()
    try:
        user = db.execute(
            "SELECT id, name, email, password_hash FROM users WHERE email = ?",
            (email,),
        ).fetchone()
    finally:
        db.close()

    if user is None or not check_password_hash(user["password_hash"], password):
        return render_template("login.html", error="Invalid email or password.", email=email)

    session['user_id'] = user['id']
    session['user_name'] = user['name']
    return redirect(url_for('dashboard'))


@app.route("/terms")
def terms():
    return render_template("terms.html")


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")


# ------------------------------------------------------------------ #
# Placeholder routes — students will implement these                  #
# ------------------------------------------------------------------ #

@app.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html", name=session['user_name'])


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been signed out.", "success")
    return redirect(url_for('landing'))


@app.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    db = get_db()
    try:
        user = db.execute(
            "SELECT id, name, email, created_at FROM users WHERE id = ?",
            (session['user_id'],),
        ).fetchone()
    finally:
        db.close()

    if user is None:
        session.clear()
        flash("Account not found. Please sign in again.", "error")
        return redirect(url_for('login'))

    if request.method == "GET":
        return render_template("profile.html", user=user)

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()

    if not name:
        return render_template("profile.html", user=user, error="Name is required.")

    if not email:
        return render_template("profile.html", user=user, error="Email is required.")

    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
        return render_template("profile.html", user=user, error="Please enter a valid email address.")

    db = get_db()
    try:
        db.execute(
            "UPDATE users SET name = ?, email = ? WHERE id = ?",
            (name, email, session['user_id']),
        )
        db.commit()
    except sqlite3.IntegrityError:
        return render_template("profile.html", user=user, error="That email is already in use by another account.")
    finally:
        db.close()

    session['user_name'] = name
    flash("Profile updated successfully.", "success")
    return redirect(url_for('profile'))


@app.route("/profile/password", methods=["POST"])
@login_required
def change_password():
    db = get_db()
    try:
        user = db.execute(
            "SELECT id, name, email, password_hash, created_at FROM users WHERE id = ?",
            (session['user_id'],),
        ).fetchone()
    finally:
        db.close()

    if user is None:
        session.clear()
        flash("Account not found. Please sign in again.", "error")
        return redirect(url_for('login'))

    current_password = request.form.get("current_password", "")
    new_password = request.form.get("new_password", "")
    confirm_password = request.form.get("confirm_password", "")

    if not check_password_hash(user["password_hash"], current_password):
        return render_template("profile.html", user=user, password_error="Current password is incorrect.")

    if len(new_password) < 8:
        return render_template("profile.html", user=user, password_error="New password must be at least 8 characters.")

    if new_password != confirm_password:
        return render_template("profile.html", user=user, password_error="New passwords do not match.")

    new_hash = generate_password_hash(new_password)
    db = get_db()
    try:
        db.execute(
            "UPDATE users SET password_hash = ? WHERE id = ?",
            (new_hash, session['user_id']),
        )
        db.commit()
    finally:
        db.close()

    flash("Password changed successfully.", "success")
    return redirect(url_for('profile'))


@app.route("/expenses/add")
def add_expense():
    return "Add expense — coming in Step 7"


@app.route("/expenses/<int:id>/edit")
def edit_expense(id):
    return "Edit expense — coming in Step 8"


@app.route("/expenses/<int:id>/delete")
def delete_expense(id):
    return "Delete expense — coming in Step 9"


if __name__ == "__main__":
    app.run(debug=True, port=5001)
