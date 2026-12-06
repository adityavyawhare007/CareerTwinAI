from functools import wraps

from flask import (
    session,
    redirect,
    url_for,
    abort
)

from database_config import database_connection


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