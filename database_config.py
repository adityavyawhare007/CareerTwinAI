import os
import sqlite3

from pathlib import Path
from contextlib import contextmanager, closing


BASE_DIR = Path(__file__).resolve().parent

DATABASE = Path(
    os.environ.get(
        "DATABASE_PATH",
        str(BASE_DIR / "database" / "career.db")
    )
).resolve()


def connect_database(database=None):

    path = Path(database or DATABASE)

    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = sqlite3.connect(
        path,
        timeout=15
    )

    connection.execute("PRAGMA foreign_keys = ON")
    connection.execute("PRAGMA busy_timeout = 15000")
    connection.execute("PRAGMA secure_delete = ON")

    return connection


@contextmanager
def database_connection(database=None):

    with closing(connect_database(database)) as connection:

        with connection:

            yield connection