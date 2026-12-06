from datetime import datetime
from xml.sax.saxutils import escape, quoteattr
from urllib.parse import urlsplit

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Flowable,
    KeepTogether
)

from learning_engine import (
    generate_roadmap,
    generate_courses,
    generate_projects
)

from job_market import market_for_report


NAVY = colors.HexColor("#142D4E")
TEAL = colors.HexColor("#087F8C")
BLUE = colors.HexColor("#2563EB")
GREEN = colors.HexColor("#15803D")
ORANGE = colors.HexColor("#B45309")
PURPLE = colors.HexColor("#6D28D9")
TEXT = colors.HexColor("#25364A")
MUTED = colors.HexColor("#64748B")
BORDER = colors.HexColor("#DCE4ED")
LIGHT = colors.HexColor("#F4F7FB")
WHITE = colors.white

PAGE_WIDTH, PAGE_HEIGHT = A4
MARGIN = 36
WIDTH = PAGE_WIDTH - 2 * MARGIN - 12


def make_styles():

    return {

        "title": ParagraphStyle(
            "ReportTitle",
            fontName="Helvetica-Bold",
            fontSize=23,
            leading=28,
            textColor=NAVY,
            spaceAfter=5
        ),

        "subtitle": ParagraphStyle(
            "Subtitle",
            fontName="Helvetica",
            fontSize=10,
            leading=14,
            textColor=MUTED
        ),

        "body": ParagraphStyle(
            "Body",
            fontName="Helvetica",
            fontSize=10,
            leading=14,
            textColor=TEXT,
            spaceAfter=4
        ),

        "small": ParagraphStyle(
            "Small",
            fontName="Helvetica",
            fontSize=8.5,
            leading=12,
            textColor=MUTED,
            spaceAfter=3
        ),

        "card_title": ParagraphStyle(
            "CardTitle",
            fontName="Helvetica-Bold",
            fontSize=11,
            leading=15,
            textColor=NAVY,
            spaceAfter=5
        ),

        "white": ParagraphStyle(
            "White",
            fontName="Helvetica-Bold",
            fontSize=11,
            leading=15,
            textColor=WHITE
        ),

        "career": ParagraphStyle(
            "Career",
            fontName="Helvetica-Bold",
            fontSize=19,
            leading=24,
            textColor=NAVY,
            spaceAfter=6
        ),

        "link": ParagraphStyle(
            "Link",
            fontName="Helvetica",
            fontSize=9,
            leading=13,
            textColor=BLUE,
            spaceAfter=3
        )
    }


STYLES = make_styles()


def para(value, style="body"):

    return Paragraph(
        escape(str(value)),
        STYLES[style]
    )


def skill_text(values, fallback="None"):

    return (
        ", ".join(str(x) for x in values)
        if values else fallback
    )


def labelled(label, value):

    return Paragraph(
        "<b>" + escape(str(label)) + ":</b> "
        + escape(str(value)),
        STYLES["body"]
    )


def resource_link(url, label=None):

    url = str(url or "").strip()

    try:
        parsed = urlsplit(url)

        valid = (
            parsed.scheme in ("http", "https")
            and parsed.netloc
        )

    except ValueError:
        valid = False

    if not valid:
        return para(
            url or "Link unavailable",
            "small"
        )

    return Paragraph(
        "<link href=" + quoteattr(url)
        + ' color="#2563EB"><u>'
        + escape(label or url)
        + "</u></link>",
        STYLES["link"]
    )


class ScoreBar(Flowable):

    def __init__(self, score, color=TEAL):

        super().__init__()

        self.score = max(
            0,
            min(100, float(score))
        )

        self.color = color
        self.width = WIDTH - 26
        self.height = 36

    def wrap(self, available_width, available_height):

        self.width = available_width

        return self.width, self.height

    def draw(self):

        canvas = self.canv

        canvas.setFillColor(self.color)
        canvas.setFont("Helvetica-Bold", 17)

        canvas.drawRightString(
            self.width,
            21,
            f"{self.score:.2f}%"
        )

        canvas.setFillColor(MUTED)
        canvas.setFont("Helvetica", 9)

        canvas.drawString(
            0,
            23,
            "Core skill coverage"
        )

        canvas.setFillColor(
            colors.HexColor("#E2E8F0")
        )

        canvas.roundRect(
            0,
            3,
            self.width,
            11,
            5,
            fill=1,
            stroke=0
        )

        filled = self.width * self.score / 100

        if filled > 0:

            canvas.setFillColor(self.color)

            canvas.roundRect(
                0,
                3,
                filled,
                11,
                min(5, filled / 2),
                fill=1,
                stroke=0
            )


def heading(story, title):

    number = 1 + sum(
        getattr(item, "_section_banner", False)
        for item in story
    )

    title_style = ParagraphStyle(
        "PremiumSectionHeading",
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=16,
        textColor=WHITE
    )

    number_style = ParagraphStyle(
        "SectionNumber",
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=16,
        textColor=WHITE,
        alignment=1
    )

    table = Table(
        [[
            Paragraph(
                f"{number:02d}",
                number_style
            ),
            Paragraph(
                escape(title.upper()),
                title_style
            )
        ]],
        colWidths=[40, WIDTH - 40]
    )

    table.setStyle(TableStyle([

        ("BACKGROUND", (0, 0), (0, 0), TEAL),

        ("BACKGROUND", (1, 0), (1, 0), NAVY),

        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),

        ("LEFTPADDING", (0, 0), (-1, -1), 10),

        ("RIGHTPADDING", (0, 0), (-1, -1), 10),

        ("TOPPADDING", (0, 0), (-1, -1), 8),

        ("BOTTOMPADDING", (0, 0), (-1, -1), 8)

    ]))

    table._section_banner = True
    table.keepWithNext = True
    table.spaceBefore = 12
    table.spaceAfter = 8

    story.append(table)


def card(title, content, accent=TEAL, background=LIGHT):

    title_style = ParagraphStyle(
        "PremiumCardTitle",
        fontName="Helvetica-Bold",
        fontSize=11,
        leading=15,
        textColor=accent
    )

    items = []

    for item in content:

        if isinstance(item, str):
            items.append(para(item))

        else:
            items.append(item)

    table = Table(
        [
            [Paragraph(escape(title), title_style)],
            [items]
        ],
        colWidths=[WIDTH]
    )

    table.setStyle(TableStyle([

        ("BACKGROUND", (0, 0), (-1, -1), background),

        ("BOX", (0, 0), (-1, -1), 0.6, BORDER),

        ("LINEBEFORE", (0, 0), (0, -1), 3, accent),

        ("LINEBELOW", (0, 0), (-1, 0), 0.6, accent),

        ("LEFTPADDING", (0, 0), (-1, -1), 13),

        ("RIGHTPADDING", (0, 0), (-1, -1), 13),

        ("TOPPADDING", (0, 0), (-1, -1), 8),

        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),

        ("VALIGN", (0, 0), (-1, -1), "TOP")

    ]))

    return KeepTogether([
        table,
        Spacer(1, 7)
    ])


def info_grid(entries):

    rows = []

    for index in range(0, len(entries), 2):

        row = []

        for label, value in entries[index:index + 2]:

            row.append([
                para(label, "small"),
                para(value, "card_title")
            ])

        if len(row) == 1:
            row.append("")

        rows.append(row)

    table = Table(
        rows,
        colWidths=[WIDTH / 2, WIDTH / 2]
    )

    table.setStyle(TableStyle([

        ("BACKGROUND", (0, 0), (-1, -1), LIGHT),

        ("GRID", (0, 0), (-1, -1), 0.5, BORDER),

        ("VALIGN", (0, 0), (-1, -1), "TOP"),

        ("LEFTPADDING", (0, 0), (-1, -1), 12),

        ("RIGHTPADDING", (0, 0), (-1, -1), 12),

        ("TOPPADDING", (0, 0), (-1, -1), 9),

        ("BOTTOMPADDING", (0, 0), (-1, -1), 7)

    ]))

    return table


def page_decoration(canvas, doc):

    canvas.saveState()

    canvas.setFillColor(NAVY)

    canvas.rect(
        0,
        PAGE_HEIGHT - 46,
        PAGE_WIDTH,
        46,
        fill=1,
        stroke=0
    )

    canvas.setFillColor(WHITE)
    canvas.setFont("Helvetica-Bold", 16)

    canvas.drawString(
        MARGIN,
        PAGE_HEIGHT - 28,
        "CareerTwinAI"
    )

    canvas.setFont("Helvetica", 8)

    canvas.drawRightString(
        PAGE_WIDTH - MARGIN,
        PAGE_HEIGHT - 27,
        "PERSONALIZED CAREER GUIDANCE"
    )

    canvas.setFillColor(TEAL)

    canvas.rect(
        0,
        PAGE_HEIGHT - 49,
        PAGE_WIDTH,
        3,
        fill=1,
        stroke=0
    )

    canvas.setStrokeColor(BORDER)

    canvas.line(
        MARGIN,
        39,
        PAGE_WIDTH - MARGIN,
        39
    )

    canvas.setFillColor(MUTED)
    canvas.setFont("Helvetica", 8)

    canvas.drawString(
        MARGIN,
        25,
        "CareerTwinAI | Career Development Report"
    )

    canvas.drawRightString(
        PAGE_WIDTH - MARGIN,
        25,
        f"Page {doc.page}"
    )

    canvas.restoreState()


def build_document(filename, story, title):

    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        leftMargin=MARGIN,
        rightMargin=MARGIN,
        topMargin=65,
        bottomMargin=53,
        title=title,
        author="CareerTwinAI"
    )

    doc.build(
        story,
        onFirstPage=page_decoration,
        onLaterPages=page_decoration
    )


def report_header(story, title, name, branch, goal):

    title_style = ParagraphStyle(
        "PremiumReportTitle",
        fontName="Helvetica-Bold",
        fontSize=22,
        leading=27,
        textColor=WHITE
    )

    subtitle_style = ParagraphStyle(
        "PremiumReportSubtitle",
        fontName="Helvetica",
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#CBD5E1")
    )

    category_style = ParagraphStyle(
        "ReportCategory",
        fontName="Helvetica-Bold",
        fontSize=9,
        leading=13,
        textColor=colors.HexColor("#5EEAD4")
    )

    banner = Table(
        [[[
            Paragraph(
                "AI-POWERED CAREER ASSESSMENT",
                category_style
            ),

            Spacer(1, 7),

            Paragraph(
                escape(title),
                title_style
            ),

            Spacer(1, 5),

            Paragraph(
                "Discover your potential. Develop your skills.",
                subtitle_style
            )

        ]]],
        colWidths=[WIDTH]
    )

    banner.setStyle(TableStyle([

        ("BACKGROUND", (0, 0), (-1, -1), NAVY),

        ("LINEBELOW", (0, 0), (-1, -1), 4, TEAL),

        ("LEFTPADDING", (0, 0), (-1, -1), 18),

        ("RIGHTPADDING", (0, 0), (-1, -1), 18),

        ("TOPPADDING", (0, 0), (-1, -1), 15),

        ("BOTTOMPADDING", (0, 0), (-1, -1), 15)

    ]))

    story.append(banner)
    story.append(Spacer(1, 12))

    story.append(info_grid([

        ("STUDENT NAME", name),

        ("ENGINEERING BRANCH", branch),

        ("PREFERRED CAREER", goal or "Not decided"),

        (
            "GENERATED ON",
            datetime.now().strftime("%d %B %Y %H:%M")
        )

    ]))

    story.append(Spacer(1, 5))


def recommendation_table(top3):

    rows = [[
        para("Rank", "white"),
        para("Career", "white"),
        para("Coverage", "white")
    ]]

    for index, item in enumerate(top3, 1):

        rows.append([

            para(f"{index:02d}"),

            para(
                item["career"],
                "card_title"
            ),

            para(f'{item["score"]}%')

        ])

    table = Table(
        rows,
        colWidths=[48, WIDTH - 140, 92],
        repeatRows=1
    )

    commands = [

        ("BACKGROUND", (0, 0), (-1, 0), NAVY),

        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [LIGHT, WHITE]),

        ("GRID", (0, 0), (-1, -1), 0.5, BORDER),

        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),

        ("LEFTPADDING", (0, 0), (-1, -1), 10),

        ("TOPPADDING", (0, 0), (-1, -1), 8),

        ("BOTTOMPADDING", (0, 0), (-1, -1), 8)

    ]

    if top3:

        commands.extend([

            ("BACKGROUND", (0, 1), (-1, 1),
             colors.HexColor("#ECFDF5")),

            ("LINEBEFORE", (0, 1), (0, 1), 3, TEAL)

        ])

    table.setStyle(TableStyle(commands))

    return table


def preferred_career_section(story, goal):

    if not goal:
        return

    heading(
        story,
        "Preferred Career Analysis"
    )

    eligibility = (

        "Sufficient profile evidence"

        if goal.get("eligible")

        else "More relevant skill evidence needed"

    )

    story.append(card(

        "Your Preferred Career",

        [

            para(
                goal["career"],
                "career"
            ),

            ScoreBar(
                goal["readiness"],
                PURPLE
            ),

            labelled(
                "Covered core groups",
                f'{goal["covered_groups"]}/'
                f'{goal["total_groups"]}'
            ),

            labelled(
                "Recommendation eligibility",
                eligibility
            )

        ],

        PURPLE,

        colors.HexColor("#F5F3FF")

    ))

    story.append(card(

        "Matched Skills",

        [skill_text(goal.get("matched", []))],

        GREEN,

        colors.HexColor("#F0FDF4")

    ))

    story.append(card(

        "Missing Core Skills",

        [skill_text(
            goal.get("missing", []),
            "All listed core skill groups covered."
        )],

        ORANGE,

        colors.HexColor("#FFF7ED")

    ))

    story.append(card(

        "Optional Skills to Learn",

        [skill_text(
            goal.get("optional_missing", [])
        )],

        BLUE

    ))

    story.append(card(

        "Known Optional Skills",

        [skill_text(
            goal.get("optional_known", [])
        )],

        GREEN

    ))


def roadmap_section(
    story,
    roadmap,
    career=None,
    goal=None
):

    heading(
        story,
        "Personalized Learning Roadmap"
    )

    if career:

        item = labelled(
            "Recommended career",
            career
        )

        item.keepWithNext = True
        story.append(item)

    if goal:

        item = labelled(
            "Preferred career",
            goal
        )

        item.keepWithNext = True
        story.append(item)

    note = para(
        "Suggested durations are approximate estimates.",
        "small"
    )

    note.keepWithNext = True
    story.append(note)

    if not roadmap:

        story.append(
            para("No roadmap items available.")
        )

    for index, item in enumerate(roadmap, 1):

        content = [

            para(
                f'{item.get("stage", "Learning")} | '
                f'{item.get("duration", "")}',
                "small"
            ),

            para(item["description"])

        ]

        if item.get("alternatives"):

            content.append(labelled(

                "Alternatives",

                skill_text(
                    item["alternatives"]
                )

            ))

        stage = item.get("stage", "").lower()

        if "preferred" in stage:
            accent = PURPLE

        elif "optional" in stage:
            accent = BLUE

        else:
            accent = TEAL

        story.append(card(

            f'STEP {index:02d} - {item["title"]}',

            content,

            accent

        ))


def courses_section(story, courses):

    heading(
        story,
        "Personalized Learning Resources"
    )

    note = para(
        "Check providers for availability, fees and certification.",
        "small"
    )

    note.keepWithNext = True
    story.append(note)

    if not courses:

        story.append(para(
            "No outstanding learning topics in this profile."
        ))

    for index, item in enumerate(courses, 1):

        content = [

            labelled(
                "Provider",
                item.get("provider", "")
            ),

            labelled(
                "Priority",
                item.get("priority", "")
            ),

            labelled(
                "Level",
                item.get("level", "")
            ),

            para(item["description"]),

            para(
                item.get(
                    "link_type",
                    "Learning resource"
                ),
                "small"
            ),

            resource_link(
                item.get("link", "")
            )

        ]

        story.append(card(

            f'COURSE {index:02d} - {item["title"]}',

            content,

            BLUE,

            colors.HexColor("#F5F8FF")

        ))


def projects_section(story, projects):

    heading(
        story,
        "Personalized Project Recommendations"
    )

    note = para(
        "Educational projects; durations are estimates.",
        "small"
    )

    note.keepWithNext = True
    story.append(note)

    if not projects:

        story.append(para(
            "No project recommendations available."
        ))

    for index, item in enumerate(projects, 1):

        content = [

            para(
                f'{item.get("difficulty", "")} | '
                f'{item.get("duration", "")}',
                "small"
            ),

            para(item["description"]),

            labelled(
                "Target skills",
                skill_text(item.get("skills", []))
            ),

            labelled(
                "Deliverable",
                item.get("deliverable", "")
            )

        ]

        description = item.get(
            "description", ""
        ).lower()

        if description.startswith(
            "career goal exploration"
        ):

            accent = PURPLE
            background = colors.HexColor("#F5F3FF")

        elif description.startswith(
            "interest exploration"
        ):

            accent = BLUE
            background = colors.HexColor("#F5F8FF")

        else:

            accent = TEAL
            background = LIGHT

        story.append(card(

            f'PROJECT {index:02d} - {item["title"]}',

            content,

            accent,

            background

        ))


def generate_report(
    filename,
    name,
    career,
    confidence,
    description,
    salary,
    skills,
    courses,
    top3,
    **extra
):

    story = []

    report_header(

        story,

        "Career Recommendation Report",

        name,

        extra.get("branch", ""),

        extra.get("goal", "Not decided")

    )

    heading(
        story,
        "Recommended Career"
    )

    story.append(card(

        "Best Matching Career",

        [

            para(
                career,
                "career"
            ),

            ScoreBar(confidence),

            labelled(
                "Selected skills relevant to this career",
                f'{extra.get("skill_match", "N/A")}%'
            ),

            labelled(
                "Covered core groups",
                f'{extra.get("covered_groups", "N/A")}/'
                f'{extra.get("total_groups", "N/A")}'
            ),

            para(extra.get("reason", "")),

            para(
                "Coverage reflects self-reported skills, "
                "not mastery, ML accuracy or employment probability.",
                "small"
            )

        ],

        TEAL,

        colors.HexColor("#ECFDF5")

    ))

    heading(
        story,
        "Top Career Recommendations"
    )

    story.append(
        recommendation_table(top3)
    )

    heading(
        story,
        "Career Overview"
    )

    story.append(card(

        extra.get("official_title", career),

        [

            para(description),

            para(
                "Related O*NET occupational group. "
                "This group may be broader than the suggested career title.",
                "small"
            )

        ],

        BLUE

    ))

    heading(
        story,
        "Technical Skill Analysis"
    )

    selected = extra.get("selected_skills")

    if selected is not None:

        story.append(card(

            "Your Selected Technical Skills",

            [skill_text(selected)],

            BLUE

        ))

    story.append(card(

        "Matched Skills",

        [skill_text(extra.get("strengths", []))],

        GREEN,

        colors.HexColor("#F0FDF4")

    ))

    story.append(card(

        "Missing Profile Skills",

        [skill_text(
            extra.get("missing", []),
            "No missing skills in this curated profile."
        )],

        ORANGE,

        colors.HexColor("#FFF7ED")

    ))

    story.append(card(

        "Career Profile Skills",

        [skill_text(skills)],

        BLUE

    ))

    story.append(card(

        "Covered Alternative Skills",

        [skill_text(
            extra.get("alternatives", [])
        )],

        TEAL

    ))

    story.append(card(

        "Optional Skills to Learn",

        [skill_text(
            extra.get("optional", [])
        )],

        BLUE

    ))

    story.append(card(

        "Known Optional Skills",

        [skill_text(
            extra.get("optional_known", [])
        )],

        GREEN

    ))

    preferred_career_section(

        story,

        extra.get("goal_analysis")

    )

    salary_start = len(story)

    heading(
        story,
        "Estimated Annual Salary"
    )


    from salary_data import compare_salaries

    comparison = extra.get("salary_comparison") or compare_salaries(
        extra.get("branch", ""),
        career,
        extra.get("goal")
    )

    for category in ("recommended", "preferred"):

        item = comparison.get(category)

        if not item:
            continue

        content = []

        if item["available"]:

            content.append(para(
                item["benchmark_type"] + " | " + item["sector"]
            ))

            content.append(Spacer(1, 6))

            salary_table = Table(
                [[
                    [
                        para(item["entry_label"]),
                        labelled("Salary", item["entry_salary"])
                    ],
                    [
                        para(item["experienced_label"]),
                        labelled("Salary", item["experienced_salary"])
                    ]
                ]],
                colWidths=[(WIDTH - 30) / 2] * 2
            )

            salary_table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
                ("BOX", (0, 0), (-1, -1), 0.6, BORDER),
                ("INNERGRID", (0, 0), (-1, -1), 0.6, BORDER),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8)
            ]))

            content.append(salary_table)

            content.append(Spacer(1, 6))

            content.append(labelled(
                "Source",
                item["source"] + " (" + item["period"] + ")"
            ))

            content.append(Paragraph(
                '<link href=' + quoteattr(item["source_url"]) +
                ' color="#2563EB"><u>View Salary Source</u></link>',
                ParagraphStyle(
                    "SalarySourceLink",
                    fontName="Helvetica",
                    fontSize=9,
                    leading=12
                )
            ))

        else:

            content.append(para(
                "Salary benchmark unavailable."
            ))

        story.append(card(
            category.title() + " Career - " + item["career"],
            content,
            accent=TEAL if category == "recommended" else PURPLE
        ))

    story.append(para(
        "Indicative Indian annual salary benchmarks, not guaranteed "
        "earnings. Actual compensation depends on qualifications, "
        "location, employer and experience. Experience brackets "
        "may differ between sources."
    ))

    story.append(Spacer(1, 8))


    salary_block = story[salary_start:]
    del story[salary_start:]
    story.append(KeepTogether(salary_block))

    heading(
        story,
        "Job Market Insights"
    )

    market = market_for_report(

        extra.get("branch", ""),

        career

    )

    story.append(card(

        "Indian Employment Context",

        [

            para(market["demand"]),

            para(market["india"]),

            resource_link(

                market["india_source"],

                "View Indian employment source"

            )

        ],

        BLUE

    ))

    story.append(card(

        "International Occupational Outlook",

        [

            para(market["outlook"]),

            para(
                market["scope"],
                "small"
            ),

            resource_link(

                market["source_url"],

                "View occupational outlook source"

            )

        ],

        TEAL

    ))

    report = dict(

        extra,

        career=career,

        skills=skills,

        branch=extra.get("branch", "")

    )

    roadmap_section(

        story,

        generate_roadmap(report),

        career,

        extra.get("goal", "Not decided")

    )

    courses_section(

        story,

        generate_courses(report)

    )

    projects_section(

        story,

        generate_projects(report)

    )

    heading(
        story,
        "Assessment Methodology"
    )

    story.append(card(

        "Hybrid Recommendation System",

        [

            para(
                "Hybrid career recommendation using weighted "
                "skill and preference matching with curated "
                "O*NET-mapped profiles."
            ),

            para(
                "A trained Random Forest model is used for "
                "ranking tie-breaking without modifying core "
                "skill coverage or career eligibility."
            )

        ],

        NAVY

    ))

    build_document(

        filename,

        story,

        "CareerTwinAI Career Recommendation Report"

    )


def generate_beginner_report(
    filename,
    report,
    courses,
    roadmap,
    projects
):

    story = []

    report_header(

        story,

        "Beginner Career Guidance Report",

        report["name"],

        report["branch"],

        report.get("goal", "Not decided")

    )

    heading(
        story,
        "Assessment Result"
    )

    story.append(card(

        "Your Career Development Journey",

        [

            para(
                "Insufficient skill evidence for a supported "
                "career recommendation."
            ),

            para(
                "No career recommendation has been assigned."
            ),

            para(
                "Skill coverage reflects self-reported skills, "
                "not professional proficiency.",
                "small"
            )

        ],

        ORANGE,

        colors.HexColor("#FFF7ED")

    ))

    goal = report.get("goal_analysis")

    if goal:

        preferred_career_section(
            story,
            goal
        )

        roadmap_section(

            story,

            roadmap,

            goal=goal["career"]

        )

        courses_section(
            story,
            courses
        )

        projects_section(
            story,
            projects
        )

    else:

        heading(
            story,
            "Explore Your Engineering Branch"
        )

        story.append(card(

            "Technical Skills to Explore",

            [

                skill_text(
                    report.get("available_skills", [])
                )

            ],

            BLUE

        ))

        heading(
            story,
            "Next Steps"
        )

        steps = [

            "Explore your interests.",

            "Practise foundational technical skills.",

            "Consider selecting a preferred career.",

            "Retake the assessment after developing relevant skills."

        ]

        for index, step in enumerate(steps, 1):

            story.append(card(

                f"STEP {index:02d}",

                [step],

                TEAL

            ))

    build_document(

        filename,

        story,

        "CareerTwinAI Beginner Career Guidance Report"

    )