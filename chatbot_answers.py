from functools import lru_cache

from chatbot_engine import (
    get_career_information,
    get_personal_context
)

from chatbot_questions import get_question
from chatbot_local import local_answer
from career_engine import get_branch_data


def items(values):

    return ", ".join(map(str, values)) if values else "None"


def numbered(values):

    return "\n".join(
        f"{i}. {value}"
        for i, value in enumerate(values, 1)
    )


def titles(values):

    return [
        str(value.get("title", value.get("step", "")))
        if isinstance(value, dict)
        else str(value)
        for value in values
    ]


@lru_cache(maxsize=200)
def career_information(branch, career):

    return get_career_information(branch, career)


GENERAL_ANSWERS = {

    "skill_improvement":
        "1. Identify your missing technical skills.\n"
        "2. Learn fundamental concepts.\n"
        "3. Practice regularly using small exercises.\n"
        "4. Complete practical projects.\n"
        "5. Review mistakes and improve your work.",

    "higher_education":
        "After completing your diploma, you may explore "
        "degree programs in your engineering branch or related fields. "
        "Direct second-year admission may be available depending "
        "on current admission rules and eligibility.",

    "degree":
        "A degree can provide advanced technical knowledge, "
        "research opportunities and eligibility for additional "
        "career and higher education pathways.",

    "job_or_degree":
        "Compare your career goals, financial circumstances, "
        "academic interests and available opportunities. "
        "A job provides practical experience, while higher "
        "education develops advanced knowledge and qualifications.",

    "higher_education_preparation":
        "Strengthen mathematics, engineering fundamentals, "
        "communication and practical skills. Check current "
        "admission requirements before applying.",

    "technology_learning":
        "Follow reliable technical documentation, complete "
        "structured courses, practice new tools and build "
        "small projects to understand emerging technologies.",

    "ai_impact":
        "Artificial Intelligence can automate repetitive tasks, "
        "support engineering design, analyze data and improve "
        "decision-making. Engineers still need domain knowledge, "
        "critical thinking and responsible judgment.",

    "automation_impact":
        "Automation changes the tasks engineers perform. "
        "Learning digital tools, troubleshooting, quality control "
        "and system integration can help engineers adapt.",

    "hr_introduction":
        "Introduce your educational background, technical skills, "
        "academic projects, achievements and career interests. "
        "Keep your introduction clear and relevant to the role.",

    "hr_strengths":
        "Choose genuine strengths relevant to the position. "
        "Support each strength with a practical example "
        "from your academic or project experience.",

    "hr_weaknesses":
        "Mention a genuine area for improvement and explain "
        "the practical steps you are taking to improve it.",

    "hr_hire":
        "Explain your relevant skills, willingness to learn, "
        "project experience and ability to contribute to the team. "
        "Support your answer with genuine examples.",

    "hr_goal":
        "Describe the technical skills you want to develop "
        "and the professional responsibilities you hope to "
        "take on as you gain experience.",

    "hr_teamwork":
        "Describe a real team project, your responsibilities, "
        "how you communicated with teammates and the result.",

    "hr_failure":
        "Explain a genuine mistake, what you learned from it "
        "and how you improved your approach afterward.",

    "hr_pressure":
        "Explain how you prioritize tasks, organize deadlines, "
        "communicate difficulties and maintain work quality.",

    "hr_salary":
        "Express reasonable expectations based on the role, "
        "location, responsibilities and reliable market benchmarks. "
        "Remain open to discussing the complete compensation package.",

    "hr_questions":
        "You can ask about training, daily responsibilities, "
        "team structure, learning opportunities and "
        "performance expectations.",

    "resume_format":
        "Include contact information, education, technical skills, "
        "academic projects, relevant certifications and genuine "
        "internship experience. Use a clean and readable format.",

    "resume_mistakes":
        "Avoid spelling mistakes, false skills, unsupported "
        "achievements, unnecessary personal information and "
        "inconsistent formatting.",

    "resume_experience":
        "Highlight academic projects, practical assignments, "
        "technical skills, workshops, volunteering and "
        "relevant certifications instead of inventing experience.",

    "resume_ats":
        "An Applicant Tracking System is software used by "
        "employers to organize and process job applications. "
        "Clear headings and relevant, genuine skills can "
        "help make a resume easier to process.",

    "resume_length":
        "A one-page resume is generally suitable for freshers. "
        "Include additional pages only when genuinely necessary.",

    "communication":
        "Practice explaining technical concepts in simple language, "
        "listen carefully, participate in discussions and "
        "request constructive feedback.",

    "problem_solving":
        "Understand the problem, divide it into smaller tasks, "
        "compare possible solutions, test your approach "
        "and review the results.",

    "teamwork":
        "Communicate clearly, respect different opinions, "
        "complete assigned responsibilities and help "
        "the team achieve shared objectives.",

    "leadership":
        "Develop responsibility, communication, planning "
        "and decision-making through academic team projects.",

    "time_management":
        "Prioritize important tasks, divide large assignments "
        "into smaller activities and maintain a realistic schedule "
        "with sufficient rest.",

    "professional_profile":
        "Create a professional profile highlighting your education, "
        "genuine skills and completed projects. Follow platform "
        "age requirements and avoid publishing private information.",

    "find_internship":
        "Explore your college placement cell, official company "
        "career pages and suitable internship programs. "
        "Verify eligibility and employer authenticity.",

    "internship_resume":
        "Prepare a concise resume highlighting relevant skills, "
        "education, academic projects and learning achievements.",

    "internship_importance":
        "Internships can provide practical exposure, "
        "professional communication experience and "
        "an understanding of workplace responsibilities.",

    "internship_safety":
        "Be cautious of guaranteed jobs, suspicious payment "
        "requests, unofficial communication and requests for "
        "unnecessary personal information. Verify offers with "
        "your college placement cell or a trusted adult.",

    "placement_process":
        "Common stages include application screening, "
        "aptitude tests, technical assessments, interviews "
        "and final selection. Processes vary by employer.",

    "aptitude":
        "Practice percentages, ratios, averages, logical reasoning, "
        "basic mathematics and verbal ability using timed exercises.",

    "group_discussion":
        "Understand the topic, communicate relevant points, "
        "listen to others and avoid interrupting participants.",

    "mock_interview":
        "Practice common HR and technical questions with "
        "teachers or classmates. Review your explanations "
        "and improve unclear answers.",

    "placement_documents":
        "Employers may request a resume, academic marksheets, "
        "certificates and identification documents. Share "
        "documents only through verified recruitment channels.",

    "system_overview":
        "CareerTwinAI is an intelligent career guidance system "
        "covering 12 engineering branches, 133 unique careers "
        "and 189 branch-career mappings.",

    "system_working":
        "CareerTwinAI collects student skills and career preferences, "
        "compares them with career profiles, calculates skill "
        "readiness and ranks eligible careers. It then provides "
        "skill gaps, salary benchmarks, courses, projects "
        "and learning roadmaps.",

    "system_ml":
        "CareerTwinAI uses a Random Forest machine learning "
        "model as a supporting ranking tie-breaker. "
        "Rule-based eligibility and skill coverage determine "
        "the primary recommendation results.",

    "system_readiness":
        "Career Readiness = "
        "(Covered Core Skill Groups / Total Core Skill Groups) x 100.\n\n"
        "Alternative skills within the same group are counted "
        "once. Optional skills do not increase core readiness. "
        "Readiness is not a probability of employment.",

    "system_salary":
        "CareerTwinAI uses Foundit Salary Trends, October 2025, "
        "for available Indian sector salary benchmarks. "
        "These are not guaranteed individual career salaries.",

    "system_market":
        "CareerTwinAI uses occupational projections from the "
        "US Bureau of Labor Statistics and Indian employment "
        "market context from available National Career Service "
        "information. These sources have different geographic "
        "coverage and should not be treated as equivalent.",

    "system_resume":
        "CareerTwinAI extracts text from PDF and DOCX resumes, "
        "detects branch-specific technical skills and allows "
        "students to confirm or correct them. Confirmed skills "
        "are used for career recommendations and gap analysis.",

    "system_technology":
        "Frontend: HTML, CSS and JavaScript.\n"
        "Backend: Python and Flask.\n"
        "Database: SQLite.\n"
        "Data processing: Pandas and NumPy.\n"
        "Machine Learning: Scikit-learn and Random Forest.\n"
        "Model storage: Joblib.\n"
        "PDF generation: ReportLab.\n"
        "Resume extraction: pypdf and python-docx.",

    "system_limitations":
        "Recommendations depend on selected skills and curated "
        "career profiles. Salary benchmarks are sector estimates. "
        "Machine learning evaluation uses synthetic data. "
        "Scanned resumes without extractable text are unsupported. "
        "The local assistant cannot answer every possible question.",

    "system_future":
        "Future improvements may include real-world validation, "
        "updated employment datasets, additional branches, "
        "multilingual support, OCR-based resume extraction "
        "and broader conversational intelligence."
}


EMERGING_TECHNOLOGIES = {

    "Computer Science & Engineering":
        "Generative AI, cloud computing, edge computing, "
        "software automation and distributed systems.",

    "Information Technology":
        "Cloud infrastructure, IT automation, observability "
        "and modern cybersecurity technologies.",

    "Artificial Intelligence & Data Science":
        "Generative AI, explainable AI, automated machine learning "
        "and modern data engineering.",

    "Artificial Intelligence & Machine Learning":
        "Multimodal AI, generative AI, edge AI and MLOps.",

    "Cyber Security Engineering":
        "Zero-trust architecture, cloud security, "
        "AI-assisted threat detection and privacy engineering.",

    "Mechanical Engineering":
        "Digital twins, additive manufacturing, computer-aided "
        "simulation and smart manufacturing.",

    "Civil Engineering":
        "Building Information Modeling, digital twins, "
        "sustainable materials and smart infrastructure.",

    "Electrical Engineering":
        "Smart grids, renewable energy, energy storage "
        "and advanced power electronics.",

    "Electronics & Telecommunication":
        "Edge computing, embedded AI, IoT, "
        "advanced wireless networks and semiconductor design.",

    "Automobile Engineering":
        "Electric vehicles, connected vehicles, "
        "battery management and advanced driver assistance.",

    "Chemical Engineering":
        "Green chemistry, sustainable process design, "
        "carbon capture and process digitalization.",

    "Robotics & Automation Engineering":
        "Collaborative robots, machine vision, "
        "digital twins and intelligent automation."
}


def personal_answer(intent, session_data):

    context = get_personal_context(session_data)

    report = context.get("assessment", {})
    resume = context.get("resume", {})

    if intent.startswith("my_resume"):

        if not resume:
            return "Please complete your resume analysis first."

        if intent == "my_resume_skills":
            return "Confirmed Skills:\n" + items(resume["skills"])

        recommendations = numbered([
            f"{r['career']}: {r['readiness']}% readiness"
            for r in resume["recommendations"]
        ])

        if not recommendations:
            recommendations = "No eligible career recommendation."

        if intent == "my_resume_careers":
            return recommendations

        return (
            f"Branch: {resume['branch']}\n"
            f"Confirmed Skills: {items(resume['skills'])}\n\n"
            f"Recommendations:\n{recommendations}"
        )

    if intent == "my_goal":

        goal = (
            report.get("goal_analysis")
            or context.get("beginner", {}).get("goal_analysis")
        )

        if not goal:
            return "Complete an assessment with a preferred career."

        return (
            f"Preferred Career: {goal['career']}\n"
            f"Readiness: {goal['readiness']}%\n"
            f"Matched Skills: {items(goal['matched'])}\n"
            f"Missing Skills: {items(goal['missing'])}"
        )

    if not report:
        return "Please complete your career assessment first."

    answers = {

        "my_assessment":
            f"Recommended Career: {report['career']}",

        "my_readiness":
            f"Skill Readiness: {report['readiness']}%\n"
            "This represents core skill coverage, "
            "not employment probability.",

        "my_strengths":
            "Matched Skills:\n" + items(report.get("strengths")),

        "my_missing":
            "Missing Skills:\n" + items(report.get("missing")),

        "my_top3":
            numbered([
                f"{r['career']}: {r['score']}% readiness"
                for r in report.get("top3", [])
            ])
    }

    return answers.get(intent, "Assessment information unavailable.")


def answer_question(branch, question_id, session_data=None):

    session_data = session_data or {}

    question = get_question(branch, question_id)

    if not question:
        raise ValueError("Invalid question.")

    intent = question["intent"]
    career = question["career"]

    if intent == "custom":
        return "Please enter your own question."

    if intent in GENERAL_ANSWERS:
        return GENERAL_ANSWERS[intent]

    if intent.startswith("my_"):
        return personal_answer(intent, session_data)

    data = get_branch_data(branch)

    if intent == "branch_careers":
        return numbered(data["careers"])

    if intent == "branch_skills":
        return numbered(data["skills"])

    if intent == "branch_subjects":
        return numbered(data["subjects"])

    if intent == "branch_interests":
        return numbered(data["interests"])

    if intent == "emerging_technology":
        return EMERGING_TECHNOLOGIES.get(
            branch, "Explore recent developments in your branch."
        )

    if intent in [
        "choose_career", "beginner_career", "career_change"
    ]:

        return (
            f"Explore careers in {branch}:\n\n"
            + numbered(data["careers"])
            + "\n\nCompare your interests, current skills and "
            "career requirements. Use the CareerTwinAI assessment "
            "to identify suitable options and learning gaps."
        )

    if not career:
        raise ValueError("Unsupported question intent: " + intent)

    info = career_information(branch, career)

    core = info["core_requirements"]
    optional = info["optional_skills"]
    salary = info["salary"]

    if intent == "overview":
        return f"{career}\n\n{info['description']}"

    if intent == "responsibilities":
        return (
            f"Occupational Responsibilities: {career}\n\n"
            f"{info['description']}\n\n"
            "Relevant role-specific skills:\n"
            + numbered(core)
        )

    if intent == "core_skills":
        return f"Core Skills for {career}:\n\n" + numbered(core)

    if intent == "optional_skills":
        return (
            f"Additional Skills for {career}:\n\n"
            + (numbered(optional) if optional else
               "No separate optional skills are listed in this profile.")
        )

    if intent == "beginner_skills":
        return (
            "Suggested Starting Skills:\n\n"
            + numbered(core[:4])
            + "\n\nLearn fundamentals before advanced tools."
        )

    if intent in ["salary", "entry_salary", "experienced_salary"]:

        if not salary.get("available"):
            return "Salary benchmark unavailable."

        lines = [f"Salary Benchmark: {career}"]

        if intent != "experienced_salary":
            lines.append(
                f"{salary['entry_label']}: {salary['entry_salary']}"
            )

        if intent != "entry_salary":
            lines.append(
                f"{salary['experienced_label']}: "
                f"{salary['experienced_salary']}"
            )

        lines.extend([
            f"Benchmark Type: {salary['benchmark_type']}",
            f"Sector: {salary.get('sector', 'Not specified')}",
            f"Source: {salary['source']}",
            f"Period: {salary['period']}",
            f"Source Link: {salary.get('source_url', '')}",
            "",
            "These are benchmarks, not guaranteed salaries."
        ])

        return "\n".join(lines)

    if intent == "job_market":

        market = info["job_market"]

        if isinstance(market, dict):

            details = "\n".join(
                f"{key.replace('_', ' ').title()}: {value}"
                for key, value in market.items()
                if isinstance(value, (str, int, float))
            )

        else:
            details = str(market)

        return (
            f"Job Market Information: {career}\n\n"
            + details
            + "\n\nOccupational projections are not "
            "guarantees of individual employment."
        )

    if intent == "courses":
        return (
            f"Recommended Courses for {career}:\n\n"
            + numbered(titles(info["courses"]))
        )

    if intent == "certifications":
        return (
            "Explore training and certifications related to:\n\n"
            + numbered(core)
            + "\n\nCheck provider recognition, eligibility, "
            "assessment requirements and current fees."
        )

    if intent in [
        "requirements", "roadmap", "beginner_roadmap",
        "career_growth"
    ]:

        return (
            f"Learning Roadmap for {career}:\n\n"
            + numbered(titles(info["roadmap"]))
        )

    if intent in ["projects", "resume_projects", "portfolio"]:

        lines = [f"Suggested Projects for {career}:"]

        for i, project in enumerate(info["projects"], 1):

            if isinstance(project, dict):

                lines.extend([
                    "",
                    f"{i}. {project.get('title', '')}",
                    str(project.get("description", "")),
                    "Skills: " + items(project.get("skills", [])),
                    "Deliverable: " + str(project.get("deliverable", ""))
                ])

            else:
                lines.append(f"{i}. {project}")

        if intent == "portfolio":
            lines.append(
                "\nDocument your objectives, implementation, "
                "results and individual contribution."
            )

        if intent == "resume_projects":
            lines.append(
                "\nInclude only projects you have genuinely completed."
            )

        return "\n".join(lines)

    if intent in [
        "internship", "internship_skills",
        "placement", "placement_skills", "resume_skills"
    ]:

        guidance = {

            "internship":
                "Learn the following skills, complete a relevant "
                "project and explore verified internship opportunities.",

            "internship_skills":
                "Demonstrate your knowledge through practical "
                "examples and completed academic projects.",

            "placement":
                "Revise these technical topics, practice aptitude "
                "and prepare explanations of your academic projects.",

            "placement_skills":
                "Practice the following role-specific skills "
                "before applying.",

            "resume_skills":
                "Highlight only the following skills that "
                "you genuinely possess."
        }

        return (
            f"{career}\n\n{guidance[intent]}\n\n"
            + numbered(core)
        )

    if intent == "technical_topics":
        return (
            f"Technical Interview Topics for {career}:\n\n"
            + numbered(core + optional)
        )

    if intent == "technical_practice":

        questions = []

        for skill in core:

            skill = skill.split(" or ")[0]

            questions.extend([
                f"What is {skill}?",
                f"How is {skill} used in {career} work?",
                f"Explain a practical application of {skill}."
            ])

        return numbered(questions)

    if intent == "career_readiness":

        return (
            f"To check readiness for {career}, complete "
            "the CareerTwinAI assessment and select this career "
            "as your preferred goal.\n\n"
            "Core Requirements:\n"
            + numbered(core)
            + "\n\nReadiness = Covered Core Skill Groups "
            "/ Total Core Skill Groups x 100."
        )

    if intent == "compare":

        other = career_information(
            branch, question["other_career"]
        )

        common = [
            skill for skill in info["skills"]
            if skill in other["skills"]
        ]

        first_only = [
            skill for skill in info["skills"]
            if skill not in other["skills"]
        ]

        second_only = [
            skill for skill in other["skills"]
            if skill not in info["skills"]
        ]

        return (
            f"{career} vs {other['career']}\n\n"
            f"{career}:\n{info['description']}\n\n"
            f"{other['career']}:\n{other['description']}\n\n"
            f"Common Listed Skills:\n{items(common)}\n\n"
            f"Skills Unique to {career} Profile:\n"
            f"{items(first_only)}\n\n"
            f"Skills Unique to {other['career']} Profile:\n"
            f"{items(second_only)}\n\n"
            f"{career} Entry Benchmark: "
            f"{salary.get('entry_salary', 'Unavailable')}\n"
            f"{other['career']} Entry Benchmark: "
            f"{other['salary'].get('entry_salary', 'Unavailable')}\n\n"
            "Salary figures are sector benchmarks. "
            "Shared occupational descriptions may occur when "
            "specialized roles map to the same occupation."
        )

    raise ValueError("Unsupported question intent: " + intent)


def answer_custom(question, session_data=None):

    if not isinstance(question, str) or not question.strip():
        return "Please enter a valid question."

    if len(question) > 2000:
        return "Please keep your question within 2000 characters."

    return local_answer(question.strip(), session_data or {})