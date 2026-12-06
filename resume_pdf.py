from datetime import datetime

from reportlab.platypus import Spacer

from pdf_generator import (
    build_document,
    heading,
    card,
    para,
    labelled,
    info_grid,
    ScoreBar,
    TEAL,
    GREEN,
    ORANGE,
    BLUE,
    PURPLE
)


def skill_list(skills):

    return ", ".join(skills) if skills else "None"


def career_section(story, title, analysis, accent):

    heading(story, title)

    story.append(card(
        analysis["career"],
        [
            ScoreBar(analysis["readiness"]),
            labelled(
                "Core Skill Coverage",
                str(analysis["readiness"]) + "%"
            ),
            para(
                f'{analysis["covered_groups"]} of '
                f'{analysis["total_groups"]} '
                'core skill groups covered.'
            ),
            labelled(
                "Recommendation Criteria",
                "Satisfied" if analysis["eligible"]
                else "Additional skill evidence required"
            )
        ],
        accent=accent
    ))

    story.append(card(
        "Matched Technical Skills",
        [para(skill_list(analysis["matched_skills"]))],
        accent=GREEN
    ))

    story.append(card(
        "Missing Core Skills",
        [para(
            skill_list(analysis["missing_skills"])
            if analysis["missing_skills"]
            else "All core skill groups covered."
        )],
        accent=ORANGE
    ))

    story.append(card(
        "Additional Skills",
        [para(skill_list(analysis["optional_skills"]))],
        accent=BLUE
    ))


def generate_resume_report(filename, result):

    story = []

    story.append(card(
        "CAREERTWINAI | RESUME ANALYSIS REPORT",
        [
            para("Personalized Career and Technical Skill Assessment"),
            para(
                "Generated on: "
                + datetime.now().strftime("%d %B %Y, %H:%M")
            )
        ],
        accent=TEAL
    ))

    heading(story, "Resume Owner Information")

    story.append(info_grid([
        ("Student Name", result["name"]),
        ("Engineering Branch", result["branch"]),
        ("Preferred Career", result["goal"] or "Not decided"),
        ("Confirmed Skills", str(result["total_skills"]))
    ]))

    story.append(Spacer(1, 10))

    heading(story, "Confirmed Technical Skills")

    story.append(card(
        "Technical Skill Profile",
        [para(skill_list(result["skills"]))],
        accent=BLUE
    ))

    heading(story, "Top Career Recommendations")

    if result["top3"]:

        for index, item in enumerate(result["top3"], 1):

            story.append(card(
                f'{index}. {item["career"]}',
                [
                    ScoreBar(item["readiness"]),
                    labelled(
                        "Core Skill Coverage",
                        str(item["readiness"]) + "%"
                    )
                ],
                accent=GREEN if index == 1 else BLUE
            ))

    else:

        story.append(card(
            "Insufficient Skill Evidence",
            [
                para(
                    "Develop additional foundational technical "
                    "skills before exploring career recommendations."
                )
            ],
            accent=ORANGE
        ))

    if result["recommended"]:

        career_section(
            story,
            "Recommended Career Analysis",
            result["recommended"],
            GREEN
        )

    if result["preferred"]:

        career_section(
            story,
            "Preferred Career Analysis",
            result["preferred"],
            PURPLE
        )

    heading(story, "Personalized Improvement Suggestions")

    for title, analysis in [
        ("Recommended Career", result["recommended"]),
        ("Preferred Career", result["preferred"])
    ]:

        if not analysis:
            continue

        content = []

        for index, suggestion in enumerate(
            analysis["suggestions"], 1
        ):

            content.append(
                para(f"{index}. {suggestion}")
            )

            content.append(Spacer(1, 5))

        story.append(card(
            title + ": " + analysis["career"],
            content,
            accent=TEAL
        ))

    if not result["recommended"] and not result["preferred"]:

        story.append(card(
            "Foundation Development",
            [
                para(
                    "Learn relevant foundational skills and "
                    "complete practical academic projects."
                ),
                para(
                    "Update your resume with skills you can "
                    "genuinely demonstrate."
                )
            ],
            accent=ORANGE
        ))

    heading(story, "Assessment Methodology")

    story.append(card(
        "Understanding Your Results",
        [
            para(
                "Career readiness represents coverage of "
                "technical skill groups using confirmed skills."
            ),
            para(
                "Automatic resume extraction identifies skill "
                "mentions rather than verified proficiency."
            ),
            para(
                "Recommendations use the existing CareerTwinAI "
                "hybrid career recommendation engine."
            ),
            para(
                "Results do not represent ATS performance, "
                "professional proficiency or employment probability."
            )
        ],
        accent=BLUE
    ))

    build_document(
        filename,
        story,
        "CareerTwinAI Resume Analysis Report"
    )