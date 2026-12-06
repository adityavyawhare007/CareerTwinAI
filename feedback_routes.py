import sqlite3

from flask import (
    Blueprint,
    render_template,
    request,
    session,
    redirect,
    url_for,
    abort
)

from database_config import database_connection
from admin_security import admin_required

feedback_bp = Blueprint("feedback", __name__)

FEATURES = [
    "Career Assessment",
    "Skill Analysis",
    "Recommended Courses",
    "Learning Roadmap",
    "Recommended Projects",
    "Career History",
    "Resume Analysis",
    "Smart Career Assistant",
    "PDF Reports",
    "Other"
]




def selected_features(value):

    if not value:
        return []

    return [
        feature for feature in FEATURES
        if feature in value.split(" | ")
    ]


def initialize_feedback():

    with database_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS user_feedback (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL UNIQUE,

                overall_rating INTEGER NOT NULL
                    CHECK(overall_rating BETWEEN 1 AND 5),

                career_rating INTEGER NOT NULL
                    CHECK(career_rating BETWEEN 1 AND 5),

                usability_rating INTEGER NOT NULL
                    CHECK(usability_rating BETWEEN 1 AND 5),

                useful_feature TEXT,
                suggestions TEXT,

                recommend TEXT NOT NULL
                    CHECK(recommend IN ('Yes', 'No', 'Maybe')),

                status TEXT NOT NULL DEFAULT 'Pending'
                    CHECK(status IN (
                        'Pending', 'Reviewed', 'Responded'
                    )),

                admin_response TEXT DEFAULT '',
                reviewed_at TEXT,
                reviewed_by INTEGER,

                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY(user_id)
                    REFERENCES users(id) ON DELETE CASCADE,

                FOREIGN KEY(reviewed_by)
                    REFERENCES users(id) ON DELETE SET NULL
            )
        """)

        columns = {
            row[1]
            for row in connection.execute(
                "PRAGMA table_info(user_feedback)"
            ).fetchall()
        }

        migrations = {
            "status":
                "TEXT NOT NULL DEFAULT 'Pending' "
                "CHECK(status IN ('Pending','Reviewed','Responded'))",

            "admin_response":
                "TEXT DEFAULT ''",

            "reviewed_at":
                "TEXT",

            "reviewed_by":
                "INTEGER REFERENCES users(id) ON DELETE SET NULL"
        }

        for column, definition in migrations.items():

            if column not in columns:

                connection.execute(
                    f"ALTER TABLE user_feedback "
                    f"ADD COLUMN {column} {definition}"
                )


@feedback_bp.after_request
def prevent_feedback_caching(response):

    response.headers["Cache-Control"] = "no-store"

    return response


@feedback_bp.route("/feedback", methods=["GET", "POST"])
def user_feedback():

    if "user" not in session:

        return redirect(url_for("login"))

    error = None
    success = False

    if request.method == "POST":

        request.max_content_length = 16384

    with database_connection() as connection:

        connection.row_factory = sqlite3.Row

        user = connection.execute(
            """
            SELECT id, full_name, email
            FROM users
            WHERE email = ?
            """,
            (session.get("email"),)
        ).fetchone()

        if not user:

            abort(403)

        existing = connection.execute(
            """
            SELECT *
            FROM user_feedback
            WHERE user_id = ?
            """,
            (user["id"],)
        ).fetchone()

        feedback = dict(existing) if existing else {}

        success = (
            request.args.get("saved") == "1"
            and existing is not None
        )

        if request.method == "POST":

            success = False

            feedback.update({
                "overall_rating":
                    request.form.get("overall_rating", ""),

                "career_rating":
                    request.form.get("career_rating", ""),

                "usability_rating":
                    request.form.get("usability_rating", ""),

                "useful_feature":
                    " | ".join(
                        dict.fromkeys(
                            request.form.getlist("useful_feature")
                        )
                    ),

                "suggestions":
                    request.form.get("suggestions", "").strip(),

                "recommend":
                    request.form.get("recommend", "")
            })

            try:

                overall = int(feedback["overall_rating"])
                career = int(feedback["career_rating"])
                usability = int(feedback["usability_rating"])

                if not all(
                    1 <= rating <= 5
                    for rating in (overall, career, usability)
                ):

                    raise ValueError

            except (ValueError, TypeError):

                error = "Please select valid ratings from 1 to 5."

            if not error:

                if feedback["recommend"] not in (
                    "Yes", "No", "Maybe"
                ):

                    error = "Please select a recommendation option."

                elif (
                    any(
                        feature not in FEATURES
                        for feature in request.form.getlist(
                            "useful_feature"
                        )
                    )
                ):

                    error = "Please select a valid feature."

                elif len(feedback["suggestions"]) > 1000:

                    error = "Suggestions must not exceed 1000 characters."

            if not error:

                feedback["useful_feature"] = " | ".join(
                    selected_features(feedback["useful_feature"])
                )

                values = (
                    overall,
                    career,
                    usability,
                    feedback["useful_feature"],
                    feedback["suggestions"],
                    feedback["recommend"]
                )

                previous_values = None

                if existing:

                    previous_values = (
                        existing["overall_rating"],
                        existing["career_rating"],
                        existing["usability_rating"],
                        existing["useful_feature"],
                        existing["suggestions"],
                        existing["recommend"]
                    )

                if previous_values != values:

                    connection.execute(
                        """
                        INSERT INTO user_feedback (
                            user_id,
                            overall_rating,
                            career_rating,
                            usability_rating,
                            useful_feature,
                            suggestions,
                            recommend
                        )
                        VALUES (?, ?, ?, ?, ?, ?, ?)

                        ON CONFLICT(user_id) DO UPDATE SET

                            overall_rating =
                                excluded.overall_rating,

                            career_rating =
                                excluded.career_rating,

                            usability_rating =
                                excluded.usability_rating,

                            useful_feature =
                                excluded.useful_feature,

                            suggestions =
                                excluded.suggestions,

                            recommend =
                                excluded.recommend,

                            status = 'Pending',
                            admin_response = '',
                            reviewed_at = NULL,
                            reviewed_by = NULL,

                            updated_at = CURRENT_TIMESTAMP
                        """,
                        (user["id"], *values)
                    )

                return redirect(
                    url_for(
                        "feedback.user_feedback",
                        saved=1
                    )
                )

    return render_template(
        "feedback.html",
        user=dict(user),
        feedback=feedback,
        features=FEATURES,
        selected_features=selected_features(
            feedback.get("useful_feature", "")
        ),
        error=error,
        success=success
    ), 400 if error else 200


@feedback_bp.route("/admin-feedback")
@admin_required
def admin_feedback():

    selected_status = request.args.get("status", "All")

    if selected_status not in (
        "All", "Pending", "Reviewed", "Responded"
    ):

        selected_status = "All"

    with database_connection() as connection:

        connection.row_factory = sqlite3.Row

        statistics = connection.execute("""
            SELECT
                COUNT(*) AS total,

                COALESCE(
                    AVG(overall_rating), 0
                ) AS overall,

                COALESCE(
                    AVG(career_rating), 0
                ) AS career,

                COALESCE(
                    AVG(usability_rating), 0
                ) AS usability,

                COALESCE(
                    SUM(
                        CASE WHEN recommend = 'Yes'
                        THEN 1 ELSE 0 END
                    ), 0
                ) AS recommended,

                COALESCE(
                    SUM(
                        CASE WHEN status = 'Pending'
                        THEN 1 ELSE 0 END
                    ), 0
                ) AS pending,

                COALESCE(
                    SUM(
                        CASE WHEN status = 'Reviewed'
                        THEN 1 ELSE 0 END
                    ), 0
                ) AS reviewed,

                COALESCE(
                    SUM(
                        CASE WHEN status = 'Responded'
                        THEN 1 ELSE 0 END
                    ), 0
                ) AS responded

            FROM user_feedback
        """).fetchone()

        feature_counts = {
            feature: 0 for feature in FEATURES
        }

        feature_records = connection.execute("""
            SELECT useful_feature
            FROM user_feedback
        """).fetchall()

        for feature_record in feature_records:

            for feature in selected_features(
                feature_record["useful_feature"]
            ):

                feature_counts[feature] += 1

        ranked_features = sorted(
            [
                {"useful_feature": feature, "total": count}
                for feature, count in feature_counts.items()
                if count > 0
            ],
            key=lambda item: (
                -item["total"],
                item["useful_feature"]
            )
        )

        popular_feature = (
            ranked_features[0] if ranked_features else None
        )

        query = """
            SELECT
                users.full_name,
                users.email,
                user_feedback.*
            FROM user_feedback
            JOIN users
                ON users.id = user_feedback.user_id
        """

        parameters = []

        if selected_status != "All":

            query += " WHERE user_feedback.status = ?"

            parameters.append(selected_status)

        query += """
            ORDER BY updated_at DESC, user_feedback.id DESC
            LIMIT 100
        """

        feedback_records = connection.execute(
            query,
            parameters
        ).fetchall()

    stats = dict(statistics)

    stats["recommend_percentage"] = round(
        stats["recommended"] / stats["total"] * 100,
        2
    ) if stats["total"] else 0

    return render_template(
        "admin_feedback.html",
        stats=stats,
        popular_feature=popular_feature,
        feature_statistics=ranked_features,
        records=feedback_records,
        selected_status=selected_status,
        success=request.args.get("saved") == "1"
    )


@feedback_bp.route(
    "/admin-feedback/<int:feedback_id>/review",
    methods=["POST"]
)
@admin_required
def review_feedback(feedback_id):

    request.max_content_length = 16384

    action = request.form.get("action", "")

    response_text = request.form.get(
        "admin_response", ""
    ).strip()

    if action not in ("review", "respond"):

        abort(400, description="Invalid feedback action.")

    if len(response_text) > 1000:

        abort(
            400,
            description="Response must not exceed 1000 characters."
        )

    if action == "respond" and not response_text:

        abort(
            400,
            description="Please enter a response."
        )

    with database_connection() as connection:

        connection.row_factory = sqlite3.Row

        administrator = connection.execute(
            """
            SELECT id
            FROM users
            WHERE email = ? AND role = 'admin'
            """,
            (session.get("email"),)
        ).fetchone()

        if not administrator:

            abort(403)

        feedback = connection.execute(
            """
            SELECT id, status, admin_response
            FROM user_feedback
            WHERE id = ?
            """,
            (feedback_id,)
        ).fetchone()

        if not feedback:

            abort(404)

        if action == "review":

            if feedback["status"] == "Pending":

                connection.execute(
                    """
                    UPDATE user_feedback
                    SET status = 'Reviewed',
                        reviewed_at = CURRENT_TIMESTAMP,
                        reviewed_by = ?
                    WHERE id = ?
                    """,
                    (
                        administrator["id"],
                        feedback_id
                    )
                )

        elif action == "respond":

            connection.execute(
                """
                UPDATE user_feedback
                SET status = 'Responded',
                    admin_response = ?,
                    reviewed_at = CURRENT_TIMESTAMP,
                    reviewed_by = ?
                WHERE id = ?
                """,
                (
                    response_text,
                    administrator["id"],
                    feedback_id
                )
            )

    return redirect(
        url_for(
            "feedback.admin_feedback",
            saved=1
        )
    )