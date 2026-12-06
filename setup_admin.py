from app import app

from database_config import database_connection


def setup_admin():

    with database_connection() as connection:

        users = connection.execute("""
            SELECT id, full_name, role
            FROM users
            ORDER BY id
        """).fetchall()

        print("=" * 55)
        print("CAREERTWINAI ADMIN SETUP")
        print("=" * 55)

        for user in users:

            print(
                f"ID: {user[0]} | "
                f"Name: {user[1]} | "
                f"Role: {user[2]}"
            )

        try:

            user_id = int(
                input("\nEnter your account ID: ")
            )

        except ValueError:

            print("Invalid account ID.")

            return

        user = connection.execute(
            "SELECT full_name FROM users WHERE id=?",
            (user_id,)
        ).fetchone()

        if not user:

            print("Account not found.")

            return

        confirmation = input(
            f"Assign admin role to {user[0]}? (yes/no): "
        )

        if confirmation.strip().lower() != "yes":

            print("Operation cancelled.")

            return

        connection.execute(
            "UPDATE users SET role=? WHERE id=?",
            ("admin", user_id)
        )

    print("=" * 55)
    print("ADMIN ROLE ASSIGNED SUCCESSFULLY")
    print("=" * 55)


if __name__ == "__main__":

    setup_admin()