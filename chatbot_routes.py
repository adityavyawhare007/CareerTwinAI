import secrets

from flask import (
    Blueprint,
    render_template,
    request,
    session,
    redirect,
    url_for,
    jsonify
)

from career_engine import get_branches
from chatbot_questions import (
    get_question_bank,
    get_question,
    get_question_statistics
)
from chatbot_answers import (
    answer_question,
    answer_custom
)


chatbot_bp = Blueprint("chatbot", __name__)


@chatbot_bp.after_request
def prevent_cache(response):

    response.headers["Cache-Control"] = "no-store"

    return response


@chatbot_bp.route("/career-assistant")
def career_assistant():

    if "user" not in session:
        return redirect(url_for("login"))

    if "chatbot_csrf" not in session:
        session["chatbot_csrf"] = secrets.token_urlsafe(32)

    statistics = get_question_statistics()

    return render_template(
        "career_assistant.html",
        branches=get_branches(),
        total_questions=sum(
            item["questions"] for item in statistics
        ),
        csrf_token=session["chatbot_csrf"]
    )


@chatbot_bp.route("/api/assistant/questions")
def assistant_questions():

    if "user" not in session:
        return jsonify(error="Please log in first."), 401

    branch = request.args.get("branch", "")

    if branch not in get_branches():
        return jsonify(error="Invalid engineering branch."), 400

    bank = get_question_bank(branch)

    categories = []

    for category, questions in bank.items():

        categories.append({
            "category": category,
            "questions": [
                {
                    "id": q["id"],
                    "question": q["question"],
                    "custom": q["intent"] == "custom"
                }
                for q in questions
            ]
        })

    return jsonify(categories=categories)


@chatbot_bp.route("/api/assistant/answer", methods=["POST"])
def assistant_answer():

    if "user" not in session:
        return jsonify(error="Please log in first."), 401

    request.max_content_length = 16384

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify(error="Invalid request."), 400

    token = data.get("csrf_token", "")
    expected = session.get("chatbot_csrf", "")

    if (
        not isinstance(token, str)
        or not token.isascii()
        or not expected
        or not secrets.compare_digest(token, expected)
    ):
        return jsonify(error="Invalid security token."), 403

    branch = data.get("branch", "")

    if branch not in get_branches():
        return jsonify(error="Invalid engineering branch."), 400

    question_id = data.get("question_id", "")

    if not isinstance(question_id, str):
        return jsonify(error="Invalid question."), 400

    question = get_question(branch, question_id)

    if not question:
        return jsonify(error="Invalid question."), 400

    try:

        if question["intent"] == "custom":

            custom = data.get("custom_question", "")

            if (
                not isinstance(custom, str)
                or not custom.strip()
                or len(custom) > 2000
            ):
                return jsonify(
                    error="Enter a question within 2000 characters."
                ), 400

            answer = answer_custom(custom, session)

        else:

            answer = answer_question(
                branch,
                question_id,
                session
            )

        return jsonify(answer=answer)

    except Exception:

        return jsonify(
            error="Unable to generate an answer. Please try again."
        ), 500