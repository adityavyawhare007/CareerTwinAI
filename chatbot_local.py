from chatbot_engine import collect_question_knowledge


def format_items(items):

    return ", ".join(map(str, items)) if items else "None"


def local_answer(question, session_data=None):

    knowledge = collect_question_knowledge(
        question,
        session_data or {}
    )

    text = question.lower().strip()
    careers = knowledge["career_information"]
    personal = knowledge["personal_context"]

    if text in ["hi", "hello", "hey", "namaste"]:

        return (
            "Hello! I am CareerTwinAI Assistant.\n\n"
            "I can help you with career guidance, "
            "skills, salaries, courses, projects, "
            "learning roadmaps and resume analysis."
        )

    if "my readiness" in text or "my assessment" in text:

        report = personal.get("assessment")

        if report:

            return (
                f"Recommended Career: {report['career']}\n"
                f"Skill Readiness: {report['readiness']}%\n"
                f"Matched Skills: "
                f"{format_items(report.get('strengths'))}\n"
                f"Missing Skills: "
                f"{format_items(report.get('missing'))}\n\n"
                "Readiness represents core skill coverage, "
                "not employment probability."
            )

        return "Please complete your career assessment first."

    if "my resume" in text:

        resume = personal.get("resume")

        if not resume:
            return "Please complete your resume analysis first."

        lines = [
            f"Branch: {resume['branch']}",
            f"Confirmed Skills: {format_items(resume['skills'])}"
        ]

        for item in resume["recommendations"]:

            lines.append(
                f"{item['career']}: "
                f"{item['readiness']}% readiness"
            )

        return "\n".join(lines)

    if careers:

        sections = []

        for career in careers:

            lines = [
                career["career"],
                f"Branch: {career['branch']}",
                "",
                career["description"],
                "",
                "Core Skill Requirements:",
                format_items(career["core_requirements"]),
                "",
                "Optional Skills:",
                format_items(career["optional_skills"])
            ]

            salary = career["salary"]

            if salary.get("available"):

                lines.extend([
                    "",
                    "Salary Benchmark:",
                    f"Entry Level: {salary.get('entry_salary')}",
                    f"Experienced: {salary.get('experienced_salary')}",
                    f"Source: {salary.get('source')}",
                    f"Period: {salary.get('period')}",
                    f"Benchmark Type: {salary.get('benchmark_type')}",
                    "These are benchmarks, not guaranteed salaries."
                ])

            if any(word in text for word in [
                "course", "learn", "study", "roadmap",
                "become", "project", "prepare"
            ]):

                lines.extend(["", "Recommended Courses:"])

                for course in career["courses"][:5]:

                    if isinstance(course, dict):
                        lines.append(
                            "- " + str(course.get("title", ""))
                        )
                    else:
                        lines.append("- " + str(course))

                lines.extend(["", "Recommended Projects:"])

                for project in career["projects"][:3]:

                    if isinstance(project, dict):
                        lines.append(
                            "- " + str(project.get("title", ""))
                        )
                    else:
                        lines.append("- " + str(project))

                lines.extend(["", "Learning Roadmap:"])

                for index, step in enumerate(
                    career["roadmap"], 1
                ):

                    if isinstance(step, dict):

                        step = step.get(
                            "title",
                            step.get("step", str(step))
                        )

                    lines.append(f"{index}. {step}")

            sections.append("\n".join(lines))

        return "\n\n--------------------\n\n".join(sections)

    if knowledge["available_careers"]:

        return (
            f"Engineering Branch: {knowledge['branch']}\n\n"
            "Available Career Opportunities:\n\n"
            + "\n".join(
                f"{i}. {career}"
                for i, career in enumerate(
                    knowledge["available_careers"], 1
                )
            )
        )

    if any(word in text for word in [
        "careertwinai", "about yourself", "who are you"
    ]):

        info = knowledge["system_information"]

        return (
            "CareerTwinAI is an intelligent career "
            "guidance system.\n\n"
            f"Engineering Branches: {info['branches']}\n"
            f"Unique Careers: {info['unique_careers']}\n"
            f"Career Mappings: {info['career_mappings']}\n\n"
            "It provides career recommendations, "
            "skill readiness analysis, salary benchmarks, "
            "resume analysis, courses, projects "
            "and learning roadmaps."
        )

    return (
        "I am currently operating in local knowledge mode.\n\n"
        "Please ask about a specific engineering branch, "
        "career, salary, required skills, courses, "
        "projects or your assessment results.\n\n"
        "General AI question answering requires "
        "the generative AI service."
    )