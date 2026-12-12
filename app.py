import sqlite3
import os
import secrets
import vulnerable
import secure

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    abort
)

from database import init_db
from test_logger import log_login, log_search

app = Flask(__name__)
app.config["SECRET_KEY"] = secrets.token_hex(32)
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Strict"

MODE = os.getenv("APP_MODE", "secure")

if MODE not in ("vulnerable", "secure"):
    raise ValueError("Invalid APP_MODE. Must be 'vulnerable' or 'secure'.")

# Select the appropriate query implementation
queries = vulnerable if MODE == "vulnerable" else secure

# Home Route
@app.route("/")
def home():
    print(session)
    if "user_id" in session:
        return redirect(url_for("employees"))
    return redirect(url_for("login"))

# Login Route
@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        user = queries.authenticate(username, password)

        # Automatic Test Logging
        if not app.testing:
            log_login(MODE, username, bool(user))
        if user:
            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            return redirect(url_for("employees"))
        error = "Invalid username or password."
    return render_template(
        "login.html",
        error=error,
        mode=MODE
    )

# Employee Search Route
@app.route("/employees", methods=["GET"])
def employees():
    if "user_id" not in session:
        return redirect(url_for("login"))

    search = request.args.get("search", "")
    results = []

    print(f"[DEBUG] Search input: {search!r}")
    print(f"[DEBUG] Application mode: {MODE}")
    print(f"[DEBUG] Testing mode: {app.testing}")

    if search:
        try:
            results = queries.search_employees(search)

            print(f"[DEBUG] Results returned: {len(results)}")

            if not app.testing:
                print("[DEBUG] Calling log_search()")

                log_search(
                    MODE,
                    search,
                    count=len(results)
                )

                print("[DEBUG] log_search() completed")

        except sqlite3.Error as error:
            print(f"[DEBUG] SQL Error: {error}")

            if not app.testing:
                log_search(
                    MODE,
                    search,
                    error=type(error).__name__
                )

            raise

    return render_template(
        "employees.html",
        employees=results,
        search=search,
        username=session["username"],
        mode=MODE
    )

# Logout Route
@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("login"))

# Restricts requests to the local machine
@app.before_request
def restrict_access():
    if request.remote_addr not in ("127.0.0.1", "::1"):
        abort(403)

# Start The Application
if __name__ == "__main__":
    init_db()
    print("Starting application...")
    print(f"Application Mode: {MODE}")
    app.run(
        host="127.0.0.1",
        port=5001,
        debug=False
    )

# End of File