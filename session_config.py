from pathlib import Path
from datetime import timedelta

from flask_session import Session
from flask_sqlalchemy import SQLAlchemy

from database_config import DATABASE


db = SQLAlchemy()


def configure_sessions(app):

    session_database = Path(DATABASE).parent / "sessions.db"

    session_database.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    app.config.update(

        SQLALCHEMY_DATABASE_URI=(
            "sqlite:///" + session_database.as_posix()
        ),

        SQLALCHEMY_TRACK_MODIFICATIONS=False,

        SESSION_TYPE="sqlalchemy",

        SESSION_SQLALCHEMY=db,

        SESSION_SQLALCHEMY_TABLE="sessions",

        SESSION_PERMANENT=True,

        SESSION_ID_LENGTH=32,

        PERMANENT_SESSION_LIFETIME=timedelta(hours=8),

        SESSION_CLEANUP_N_REQUESTS=100

    )

    db.init_app(app)

    Session(app)