import os
from contextlib import contextmanager

import psycopg2
from dotenv import load_dotenv
from flask import Flask, jsonify, request, session
from psycopg2.extras import Json
from werkzeug.security import check_password_hash, generate_password_hash

load_dotenv()

app = Flask(__name__)

app.secret_key = os.environ["SECRET_KEY"]

app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=os.getenv("COOKIE_SECURE") == "1",
    MAX_CONTENT_LENGTH=2_000_000,
)


@contextmanager
def db():
    conn = psycopg2.connect(os.environ["DATABASE_URL"])

    try:
        with conn, conn.cursor() as cur:
            yield cur
    finally:
        conn.close()


@app.cli.command("init-db")
def init_db():
    with db() as cur, open(os.path.join(app.root_path, "schema.sql")) as f:
        cur.execute(f.read())

    print("Database initialized.")


@app.get("/")
def home():
    return app.send_static_file("index.html")


@app.get("/health")
def health():
    with db() as cur:
        cur.execute("SELECT 1")

    return jsonify(status="ok")


@app.errorhandler(psycopg2.Error)
def database_error(error):
    app.logger.exception("Database operation failed")
    return jsonify(error="Database unavailable or operation failed"), 503


@app.post("/api/register")
def register():
    data = request.get_json()

    email = str(data.get("email", "")).strip().lower()
    name = str(data.get("name", "")).strip()
    password = data.get("password", "")

    if (
        not name
        or "@" not in email
        or not isinstance(password, str)
        or not 8 <= len(password) <= 256
    ):
        return (
            jsonify(
                error="Enter a name, email and password of at least 8 characters"
            ),
            400,
        )

    with db() as cur:
        cur.execute(
            """
            INSERT INTO users(email, password_hash, profile)
            VALUES (%s, %s, %s)
            ON CONFLICT(email) DO NOTHING
            RETURNING id
            """,
            (
                email,
                generate_password_hash(password),
                Json({"name": name, "email": email}),
            ),
        )

        row = cur.fetchone()

    if not row:
        return jsonify(error="Email already registered"), 409

    session.clear()
    session["uid"] = row[0]

    return jsonify(ok=True)


@app.post("/api/login")
def login():
    data = request.get_json()

    email = str(data.get("email", "")).strip().lower()
    password = data.get("password", "")

    with db() as cur:
        cur.execute(
            "SELECT id, password_hash FROM users WHERE email=%s",
            (email,),
        )
        row = cur.fetchone()

    if (
        not row
        or not isinstance(password, str)
        or not check_password_hash(row[1], password)
    ):
        return jsonify(error="Invalid email or password"), 401

    session.clear()
    session["uid"] = row[0]

    return jsonify(ok=True)


@app.post("/api/logout")
def logout():
    session.clear()
    return jsonify(ok=True)


@app.get("/api/workspace")
def workspace():
    if not session.get("uid"):
        return jsonify(active=False, jobs=[], profile={})

    with db() as cur:
        cur.execute(
            "SELECT jobs, profile, email FROM users WHERE id=%s",
            (session["uid"],),
        )
        row = cur.fetchone()

    if not row:
        session.clear()
        return jsonify(active=False, jobs=[], profile={})

    return jsonify(
        active=True,
        jobs=row[0],
        profile={**row[1], "email": row[2]},
    )


@app.post("/api/jobs")
def jobs():
    if not session.get("uid"):
        return jsonify(error="Sign in required"), 401

    data = request.get_json()

    keys = (
        "id",
        "company",
        "role",
        "date",
        "status",
        "location",
        "salary",
        "interview",
        "link",
        "notes",
    )

    valid_statuses = (
        "Saved",
        "Applied",
        "Interviewing",
        "Offered",
        "Rejected",
        "Accepted",
    )

    if (
        not isinstance(data, list)
        or any(
            not isinstance(job, dict)
            or not all(
                isinstance(job.get(key), str) and job[key]
                for key in keys[:5]
            )
            or job["status"] not in valid_statuses
            or any(not isinstance(value, str) for value in job.values())
            for job in data
        )
    ):
        return jsonify(error="Invalid application data"), 400

    with db() as cur:
        cur.execute(
            "UPDATE users SET jobs=%s WHERE id=%s",
            (Json(data), session["uid"]),
        )

    return jsonify(ok=True)


@app.post("/api/profile")
def profile():
    if not session.get("uid"):
        return jsonify(error="Sign in required"), 401

    data = request.get_json()

    if not isinstance(data, dict) or any(
        not isinstance(value, str) for value in data.values()
    ):
        return jsonify(error="Invalid profile"), 400

    # Login email is fixed in this minimal version.
    data.pop("email", None)

    with db() as cur:
        cur.execute(
            "UPDATE users SET profile=%s WHERE id=%s",
            (Json(data), session["uid"]),
        )

    return jsonify(ok=True)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
