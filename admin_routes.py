from flask import Blueprint, render_template, request, abort

from admin_security import admin_required
from database_config import database_connection


admin_bp = Blueprint("admin", __name__)


@admin_bp.after_request
def prevent_cache(response):

    response.headers["Cache-Control"] = "no-store"

    return response


@admin_bp.route("/admin-dashboard")
@admin_required
def admin_dashboard():

    search = request.args.get("search", "").strip()[:100]

    career_filter = request.args.get("career", "").strip()[:150]

    with database_connection() as connection:

        total_users = connection.execute(
            "SELECT COUNT(*) FROM users"
        ).fetchone()[0]

        total_students = connection.execute(
            "SELECT COUNT(*) FROM users WHERE role='student'"
        ).fetchone()[0]

        total_admins = connection.execute(
            "SELECT COUNT(*) FROM users WHERE role='admin'"
        ).fetchone()[0]

        total_assessments = connection.execute(
            "SELECT COUNT(*) FROM prediction_history"
        ).fetchone()[0]

        top_careers = connection.execute("""
            SELECT career, COUNT(*) AS total
            FROM prediction_history
            WHERE career IS NOT NULL
            GROUP BY career
            ORDER BY total DESC, career
            LIMIT 10
        """).fetchall()

        careers = connection.execute("""
            SELECT DISTINCT career
            FROM prediction_history
            WHERE career IS NOT NULL
            ORDER BY career
        """).fetchall()

        if career_filter:

            recent_assessments = connection.execute("""
                SELECT career, prediction_date
                FROM prediction_history
                WHERE career = ?
                ORDER BY id DESC
                LIMIT 100
            """, (career_filter,)).fetchall()

        else:

            recent_assessments = connection.execute("""
                SELECT career, prediction_date
                FROM prediction_history
                ORDER BY id DESC
                LIMIT 10
            """).fetchall()

        students = connection.execute("""
            SELECT id, full_name, education,
                (
                    SELECT COUNT(*)
                    FROM prediction_history AS p
                    WHERE p.email = users.email
                )
            FROM users
            WHERE role = 'student'
            AND (
                instr(lower(full_name), lower(?)) > 0
                OR CAST(id AS TEXT) = ?
            )
            ORDER BY id DESC
            LIMIT 100
        """, (search, search)).fetchall()

    return render_template(

        "admin_dashboard.html",

        total_users=total_users,
        total_students=total_students,
        total_admins=total_admins,
        total_assessments=total_assessments,
        top_careers=top_careers,
        recent_assessments=recent_assessments,
        students=students,
        careers=careers,
        search=search,
        career_filter=career_filter

    )


@admin_bp.route("/admin/student/<int:student_id>")
@admin_required
def student_details(student_id):

    with database_connection() as connection:

        student = connection.execute("""
            SELECT id, full_name, education
            FROM users
            WHERE id = ? AND role = 'student'
        """, (student_id,)).fetchone()

        if not student:

            abort(404)

        assessments = connection.execute("""
            SELECT career, prediction_date
            FROM prediction_history
            WHERE email = (
                SELECT email FROM users WHERE id = ?
            )
            ORDER BY id DESC
            LIMIT 100
        """, (student_id,)).fetchall()

        total_assessments = connection.execute("""
            SELECT COUNT(*)
            FROM prediction_history
            WHERE email = (
                SELECT email FROM users WHERE id = ?
            )
        """, (student_id,)).fetchone()[0]

    return render_template(

        "admin_student.html",

        student=student,
        assessments=assessments,
        total_assessments=total_assessments

    )