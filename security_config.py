import os
import secrets

from pathlib import Path
from datetime import timedelta


BASE_DIR = Path(__file__).resolve().parent

SECRET_FILE = BASE_DIR / ".secret_key"


def get_secret_key():


    import os

    production_mode = (
        os.environ.get("RENDER", "").lower() == "true"
        or os.environ.get("APP_ENV", "").lower() == "production"
    )

    if production_mode:
        production_key = os.environ.get("SECRET_KEY", "").strip()

        if len(production_key) < 32:
            raise RuntimeError(
                "Production requires a SECRET_KEY of at least 32 characters."
            )

        return production_key

    environment_key = os.environ.get("SECRET_KEY")

    if environment_key:

        if len(environment_key) < 32:
            raise RuntimeError("SECRET_KEY is too short.")

        return environment_key

    if os.environ.get("RENDER", "").lower() == "true":

        raise RuntimeError(
            "SECRET_KEY must be configured on Render."
        )

    if not SECRET_FILE.exists():

        try:

            with SECRET_FILE.open("x", encoding="utf-8") as file:

                file.write(secrets.token_hex(32))

        except FileExistsError:

            pass

    key = SECRET_FILE.read_text(
        encoding="utf-8"
    ).strip()

    if len(key) < 32:

        raise RuntimeError("Invalid local secret key.")

    return key


def configure_security(app):

    production = (
        os.environ.get("RENDER", "").lower() == "true"
        or os.environ.get("APP_ENV") == "production"
    )

    app.config.update(

        SECRET_KEY=get_secret_key(),

        SESSION_COOKIE_HTTPONLY=True,

        SESSION_COOKIE_SECURE=production,

        SESSION_COOKIE_SAMESITE="Lax",

        PERMANENT_SESSION_LIFETIME=timedelta(hours=8),

        SESSION_REFRESH_EACH_REQUEST=False

    )