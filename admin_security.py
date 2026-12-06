import os

from functools import wraps

from flask import (
    session,
    redirect,
    url_for,
    abort
)

from database_config import database_connection

from password_security import hash_password


def initialize_admin_security():

    with database_connection() as connection:

        connection.execute("BEGIN IMMEDIATE")

        columns = [
            row[1]
            for row in connection.execute(
                "PRAGMA table_info(users)"
            ).fetchall()
        ]

        if "role" not in columns:

            connection.execute("""
                ALTER TABLE users
                ADD COLUMN role TEXT NOT NULL
                DEFAULT 'student'
                CHECK(role IN ('student', 'admin'))
            """)

    initialize_production_admin()


def initialize_production_admin():

    if os.environ.get("APP_ENV") != "production":
        return

    email = os.environ.get("ADMIN_EMAIL", "").strip()

    password = os.environ.get("ADMIN_PASSWORD", "")

    if not email or not password:
        return

    if len(password) < 16:
        raise RuntimeError(
            "Admin password must contain at least 16 characters."
        )

    with database_connection() as connection:

        connection.execute("BEGIN IMMEDIATE")

        existing = connection.execute(
            "SELECT id, role FROM users WHERE email=?",
            (email,)
        ).fetchone()

        if existing:

            if existing[1] != "admin":
                raise RuntimeError(
                    "Admin email conflicts with an existing student account."
                )

            return

        connection.execute("""
            INSERT INTO users
            (full_name, email, mobile, education, password, role)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            "Administrator",
            email,
            "0000000000",
            "Administrator",
            hash_password(password),
            "admin"
        ))

    print("Production administrator initialized successfully.")


def get_user_role(email):

    if not email:
        return None

    with database_connection() as connection:

        user = connection.execute(
            "SELECT role FROM users WHERE email=?",
            (email,)
        ).fetchone()

    return user[0] if user else None


def is_admin():

    if "user" not in session:
        return False

    return get_user_role(
        session.get("email")
    ) == "admin"


def admin_required(function):

    @wraps(function)
    def protected_route(*args, **kwargs):

        if "user" not in session:

            return redirect(url_for("login"))

        if not is_admin():

            abort(403)

        return function(*args, **kwargs)

    return protected_route