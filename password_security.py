import sqlite3
import hmac

from contextlib import closing
from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)


def is_hashed(password):

    return password.startswith(
        ("scrypt:", "pbkdf2:")
    )


def hash_password(password):

    return generate_password_hash(
        password,
        method="scrypt"
    )


def verify_password(stored_password, entered_password):

    if not isinstance(stored_password, str):
        return False

    if not isinstance(entered_password, str):
        return False

    if not is_hashed(stored_password):
        return False

    try:

        return check_password_hash(
            stored_password,
            entered_password
        )

    except (ValueError, TypeError):

        return False


def migrate_passwords(database):

    migrated = 0
    already_secure = 0

    with closing(sqlite3.connect(database)) as connection:

        with connection:

            connection.execute("BEGIN IMMEDIATE")

            users = connection.execute(
                "SELECT id, password FROM users"
            ).fetchall()

            for user_id, password in users:

                if is_hashed(password):

                    already_secure += 1

                    continue

                connection.execute(
                    "UPDATE users SET password=? WHERE id=?",
                    (hash_password(password), user_id)
                )

                migrated += 1

    return {
        "total_users": len(users),
        "migrated": migrated,
        "already_secure": already_secure
    }