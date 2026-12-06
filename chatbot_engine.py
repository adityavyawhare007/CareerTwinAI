import re
from functools import lru_cache

from career_engine import (
    careers,
    get_branches,
    get_branch_data,
    get_career_skills,
    analyze_career_goal,
    recommend_careers
)

from salary_data import get_salary_details
from job_market import market_for_report
from learning_engine import (
    generate_courses,
    generate_projects,
    generate_roadmap
)


def normalize_text(text):
    return re.sub(r"\s+", " ", str(text).lower()).strip()


@lru_cache(maxsize=1)
def build_knowledge_index():

    branches = {}
    career_index = {}

    for branch in get_branches():

        data = get_branch_data(branch)
        branches[branch] = data

        for career in data["careers"]:
            career_index.setdefault(career, []).append(branch)

    return branches, career_index


def find_careers(question):

    _, career_index = build_knowledge_index()

    text = normalize_text(question)
    matches = []
    occupied = []

    for career in sorted(
        career_index,
        key=len,
        reverse=True
    ):

        pattern = (
            r"(?<!\w)"
            + re.escape(normalize_text(career))
            + r"(?!\w)"
        )

        for match in re.finditer(pattern, text):

            start, end = match.span()

            if any(
                start < b and end > a
                for a, b in occupied
            ):
                continue

            occupied.append((start, end))
            matches.append((start, career))

    return list(dict.fromkeys(
        career for _, career in sorted(matches)
    ))


def find_branch(question):

    text = normalize_text(question)

    aliases = {
        "cse": "Computer Science & Engineering",
        "computer science": "Computer Science & Engineering",
        "information technology": "Information Technology",
        "mechanical": "Mechanical Engineering",
        "civil": "Civil Engineering",
        "electrical": "Electrical Engineering",
        "electronics": "Electronics & Telecommunication",
        "automobile": "Automobile Engineering",
        "chemical": "Chemical Engineering",
        "robotics": "Robotics & Automation Engineering",
        "ai and ds": "Artificial Intelligence & Data Science",
        "ai and ml": "Artificial Intelligence & Machine Learning",
        "cyber security": "Cyber Security Engineering"
    }

    for branch in sorted(
        get_branches(),
        key=len,
        reverse=True
    ):

        if normalize_text(branch) in text:
            return branch

    for alias, branch in aliases.items():

        if re.search(
            r"(?<!\w)" + re.escape(alias) + r"(?!\w)",
            text
        ):
            return branch

    return None


def get_career_information(branch, career):

    rows = careers[
        (careers["Engineering Branch"] == branch)
        & (careers["Career"] == career)
    ]

    if rows.empty:
        return None

    row = rows.iloc[0]

    skills = get_career_skills(
        row["O*NET-SOC Code"],
        career,
        branch
    )

    analysis = analyze_career_goal(
        branch,
        career,
        []
    )

    report = {
        "career": career,
        "branch": branch,
        "goal": career,
        "goal_analysis": None,
        "strengths": [],
        "missing": analysis["missing"],
        "optional": analysis["optional_missing"],
        "alternatives": [],
        "interest": "",
        "favorite_subject": "",
        "technical_skill_level": "Beginner",
        "experience": ""
    }

    return {
        "career": career,
        "branch": branch,
        "description": row["Description"],
        "official_title": row.get(
            "Official Title", career
        ),
        "skills": skills,
        "core_requirements": analysis["missing"],
        "optional_skills": analysis["optional_missing"],
        "salary": get_salary_details(branch, career),
        "job_market": market_for_report(branch, career),
        "courses": generate_courses(report),
        "projects": generate_projects(report),
        "roadmap": generate_roadmap(report)
    }


def get_personal_context(session_data):

    report = session_data.get("report") or {}
    beginner = session_data.get("beginner_report") or {}
    resume = session_data.get("resume_report_input") or {}

    context = {}

    if report:

        allowed = [
            "branch",
            "career",
            "goal",
            "readiness",
            "strengths",
            "missing",
            "optional",
            "top3",
            "goal_analysis",
            "covered_groups",
            "total_groups"
        ]

        context["assessment"] = {
            key: report[key]
            for key in allowed
            if key in report
        }

    if beginner:

        context["beginner"] = {
            "branch": beginner.get("branch"),
            "goal": beginner.get("goal"),
            "goal_analysis": beginner.get("goal_analysis")
        }

    if resume:

        branch = resume.get("branch")
        skills = resume.get("skills", [])
        goal = resume.get("goal", "")

        if branch in get_branches():

            valid_careers = get_branch_data(
                branch
            )["careers"]

            if goal not in valid_careers:
                goal = ""

            results = recommend_careers(
                branch,
                skills,
                top_n=3,
                career_goal=goal
            )

            context["resume"] = {
                "branch": branch,
                "skills": skills,
                "goal": goal,
                "recommendations": [
                    {
                        "career": item["Career"],
                        "readiness": item["Skill Readiness"],
                        "matched": item["Matched Skills"],
                        "missing": item["Missing Skills"]
                    }
                    for item in results
                ],
                "goal_analysis": analyze_career_goal(
                    branch,
                    goal,
                    skills
                )
            }

    return context


def collect_question_knowledge(
    question,
    session_data=None
):

    session_data = session_data or {}

    branches, career_index = build_knowledge_index()

    personal = get_personal_context(session_data)

    branch = find_branch(question)

    matched_careers = find_careers(question)

    if not branch:

        for key in ("assessment", "resume", "beginner"):

            if personal.get(key, {}).get("branch"):
                branch = personal[key]["branch"]
                break

    if not matched_careers:

        assessment = personal.get("assessment", {})
        resume = personal.get("resume", {})

        if assessment.get("career"):
            matched_careers.append(
                assessment["career"]
            )

        elif resume.get("recommendations"):
            matched_careers.append(
                resume["recommendations"][0]["career"]
            )

    information = []

    for career in matched_careers[:5]:

        available = career_index.get(career, [])

        if not available:
            continue

        selected_branch = (
            branch if branch in available
            else available[0]
        )

        data = get_career_information(
            selected_branch,
            career
        )

        if data:
            information.append(data)

    return {
        "question": question,
        "branch": branch,
        "career_information": information,
        "personal_context": personal,
        "available_careers": (
            branches[branch]["careers"]
            if branch in branches else []
        ),
        "system_information": {
            "name": "CareerTwinAI",
            "branches": len(branches),
            "unique_careers": len(career_index),
            "career_mappings": sum(
                len(data["careers"])
                for data in branches.values()
            ),
            "readiness_definition": (
                "Percentage of core skill groups covered. "
                "It is not a probability of employment."
            ),
            "salary_definition": (
                "Available salary benchmarks, not "
                "guaranteed individual salaries."
            )
        }
    }