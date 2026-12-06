from flask import request, session
from flask_wtf.csrf import CSRFProtect
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

csrf = CSRFProtect()

limiter = Limiter(
    key_func=get_remote_address,
    default_limits=[],
    storage_uri="memory://"
)


def configure_authentication_security(app):

    app.config["WTF_CSRF_ENABLED"] = True
    app.config["WTF_CSRF_TIME_LIMIT"] = 3600

    csrf.init_app(app)
    app.jinja_env.globals["global_csrf_token"] = app.jinja_env.globals["csrf_token"]
    limiter.init_app(app)

    for name in ("resume", "chatbot"):

        blueprint = app.blueprints.get(name)

        if blueprint is not None:
            csrf.exempt(blueprint)

    app.view_functions["login"] = limiter.limit(
        "10 per minute",
        methods=["POST"]
    )(app.view_functions["login"])

    app.view_functions["register"] = limiter.limit(
        "5 per minute",
        methods=["POST"]
    )(app.view_functions["register"])

    @app.after_request
    def protect_private_pages(response):

        if "user" in session or request.endpoint in (
            "login", "register", "logout"
        ):

            response.headers["Cache-Control"] = "no-store"

        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"

        return response