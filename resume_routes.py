from flask import (
    Blueprint, render_template, request,
    redirect, url_for, session
)

from secrets import token_urlsafe
from hmac import compare_digest

from career_engine import (
    get_branches,
    get_branch_data,
    recommend_careers
)

from resume_engine import (
    analyze_resume,
    analyze_resume_career,
    MAX_FILE_SIZE
)


resume_bp = Blueprint("resume", __name__)


@resume_bp.after_request
def prevent_resume_caching(response):
    response.headers["Cache-Control"] = "no-store"
    return response


def resume_page(error=None, review=None, result=None):

    if "resume_csrf" not in session:
        session["resume_csrf"] = token_urlsafe(32)

    branch_data = {
        branch: get_branch_data(branch)
        for branch in get_branches()
    }

    return render_template(
        "resume_analysis.html",
        branch_data=branch_data,
        error=error,
        review=review,
        result=result,
        csrf_token=session["resume_csrf"]
    )


@resume_bp.route("/resume-analysis", methods=["GET", "POST"])
def resume_analysis():

    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "GET":
        return resume_page()

    request.max_content_length = MAX_FILE_SIZE + 262144

    token = request.form.get("csrf_token", "")
    expected = session.get("resume_csrf", "")

    if not expected or not token.isascii() or not compare_digest(token, expected):
        return resume_page("Invalid form request."), 400

    name = request.form.get("full_name", "").strip()

    if not name or len(name) > 100:
        return resume_page("Enter a valid resume owner name."), 400

    branch = request.form.get("branch", "")
    goal = request.form.get("career_goal", "")

    if branch not in get_branches():
        return resume_page("Select a valid engineering branch."), 400

    data = get_branch_data(branch)

    if goal and goal not in data["careers"]:
        return resume_page("Select a valid career goal."), 400

    uploaded = request.files.get("resume")

    if not uploaded or not uploaded.filename:
        return resume_page("Please select a resume."), 400

    try:

        analysis = analyze_resume(
            uploaded.filename,
            uploaded.stream.read(MAX_FILE_SIZE + 1),
            branch
        )

    except ValueError as error:
        return resume_page(str(error)), 400

    review = {
        "name": name,
        "branch": branch,
        "goal": goal,
        "detected": analysis["detected_skills"],
        "skills": data["skills"]
    }

    return resume_page(review=review)


@resume_bp.route("/resume-result", methods=["POST"])
def resume_result():

    if "user" not in session:
        return redirect(url_for("login"))

    request.max_content_length = 65536

    token = request.form.get("csrf_token", "")
    expected = session.get("resume_csrf", "")

    if not expected or not token.isascii() or not compare_digest(token, expected):
        return resume_page("Invalid form request."), 400

    name = request.form.get("full_name", "").strip()

    if not name or len(name) > 100:
        return resume_page("Enter a valid resume owner name."), 400

    branch = request.form.get("branch", "")
    goal = request.form.get("career_goal", "")

    if branch not in get_branches():
        return resume_page("Invalid engineering branch."), 400

    data = get_branch_data(branch)

    if goal and goal not in data["careers"]:
        return resume_page("Invalid career goal."), 400

    skills = request.form.getlist("technical_skills")

    if any(skill not in data["skills"] for skill in skills):
        return resume_page("Invalid skill selection."), 400

    skills = sorted(set(skills), key=str.lower)

    recommendations = recommend_careers(
        branch,
        skills,
        top_n=3,
        career_goal=goal
    )

    top3 = [
        {
            "career": item["Career"],
            "readiness": item["Skill Readiness"]
        }
        for item in recommendations
    ]

    recommended = None
    preferred = None

    if recommendations:

        recommended = analyze_resume_career(
            branch,
            recommendations[0]["Career"],
            skills
        )

    if goal:

        preferred = analyze_resume_career(
            branch,
            goal,
            skills
        )

    result = {
        "name": name,
        "branch": branch,
        "goal": goal,
        "skills": skills,
        "total_skills": len(skills),
        "top3": top3,
        "recommended": recommended,
        "preferred": preferred
    }


    session["resume_report_input"] = {
        "name": name,
        "branch": branch,
        "goal": goal,
        "skills": skills
    }

    return resume_page(result=result)


@resume_bp.route("/download-resume-report", methods=["GET"])
def download_resume_report():

    if "user" not in session:
        return redirect(url_for("login"))

    saved = session.get("resume_report_input")

    if not saved:
        return redirect(url_for("resume.resume_analysis"))

    from io import BytesIO
    from flask import send_file
    from resume_pdf import generate_resume_report

    branch = saved["branch"]
    goal = saved["goal"]
    skills = saved["skills"]

    recommendations = recommend_careers(
        branch,
        skills,
        top_n=3,
        career_goal=goal
    )

    result = {
        "name": saved["name"],
        "branch": branch,
        "goal": goal,
        "skills": skills,
        "total_skills": len(skills),
        "top3": [
            {
                "career": item["Career"],
                "readiness": item["Skill Readiness"]
            }
            for item in recommendations
        ],
        "recommended": analyze_resume_career(
            branch,
            recommendations[0]["Career"],
            skills
        ) if recommendations else None,
        "preferred": analyze_resume_career(
            branch,
            goal,
            skills
        ) if goal else None
    }

    buffer = BytesIO()

    generate_resume_report(buffer, result)

    buffer.seek(0)

    return send_file(
        buffer,
        mimetype="application/pdf",
        as_attachment=True,
        download_name="CareerTwinAI_Resume_Analysis.pdf"
    )
