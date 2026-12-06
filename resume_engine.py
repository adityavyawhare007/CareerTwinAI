import re
from io import BytesIO
from pathlib import Path

from pypdf import PdfReader
from docx import Document

from career_engine import get_branch_data


MAX_FILE_SIZE = 5 * 1024 * 1024
MAX_PAGES = 20
MAX_TEXT_LENGTH = 100000

ALLOWED_EXTENSIONS = {".pdf", ".docx"}


SKILL_ALIASES = {
    "JavaScript": ["JS", "Java Script"],
    "Python": ["Python 3", "Python3"],
    "Machine Learning": ["ML"],
    "Deep Learning": ["DL"],
    "Natural Language Processing": ["NLP"],
    "Data Structures": ["DSA", "Data Structures and Algorithms"],
    "React": ["ReactJS", "React.js"],
    "Node.js": ["NodeJS", "Node JS"],
    "AWS": ["Amazon Web Services"],
    "Azure": ["Microsoft Azure"],
    "SQL": ["Structured Query Language"],
    "Excel": ["Microsoft Excel", "MS Excel"],
    "PLC": ["Programmable Logic Controller"],
    "SCADA": ["Supervisory Control and Data Acquisition"],
    "IoT": ["Internet of Things"],
    "AutoCAD": ["Autodesk AutoCAD"],
    "SolidWorks": ["Solid Works"],
    "Scikit-learn": ["Sklearn", "Scikit Learn"],
    "ROS": ["Robot Operating System"],
    "UI Design": ["User Interface Design"],
    "UX Research": ["User Experience Research"],
    "Git": ["GitHub", "GitLab"]
}


def extract_resume_text(filename, file_data):

    extension = Path(filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise ValueError("Only PDF and DOCX resumes are supported.")

    if not file_data:
        raise ValueError("The uploaded file is empty.")

    if len(file_data) > MAX_FILE_SIZE:
        raise ValueError("Resume size must not exceed 5 MB.")

    try:

        if extension == ".pdf":

            reader = PdfReader(BytesIO(file_data))

            if reader.is_encrypted:
                raise ValueError(
                    "Password-protected PDFs are not supported."
                )

            if len(reader.pages) > MAX_PAGES:
                raise ValueError(
                    "Resume must not exceed 20 pages."
                )

            text = "\n".join(
                page.extract_text() or ""
                for page in reader.pages
            )

        else:

            document = Document(BytesIO(file_data))

            parts = [
                paragraph.text
                for paragraph in document.paragraphs
            ]

            for table in document.tables:

                for row in table.rows:

                    for cell in row.cells:

                        parts.append(cell.text)

            text = "\n".join(parts)

    except ValueError:
        raise

    except Exception:
        raise ValueError(
            "Unable to read the resume. Upload a valid file."
        ) from None

    text = text.strip()

    if not text:
        raise ValueError(
            "No readable text found. Upload a text-based resume."
        )

    return text[:MAX_TEXT_LENGTH]


def skill_exists(text, skill):

    terms = [skill] + SKILL_ALIASES.get(skill, [])

    for term in terms:

        pattern = (
            r"(?<![\w+#])"
            + re.escape(term)
            + r"(?![\w+#])"
        )

        flags = 0 if term.upper() == "C" else re.IGNORECASE

        if re.search(pattern, text, flags):
            return True

    return False


def detect_resume_skills(text, branch):

    branch_data = get_branch_data(branch)

    available_skills = branch_data["skills"]

    detected = []

    for skill in available_skills:

        if skill_exists(text, skill):
            detected.append(skill)

    return sorted(set(detected), key=str.lower)


def analyze_resume(filename, file_data, branch):

    text = extract_resume_text(filename, file_data)

    skills = detect_resume_skills(text, branch)

    return {
        "filename": Path(filename).name,
        "branch": branch,
        "detected_skills": skills,
        "total_detected": len(skills),
        "word_count": len(text.split()),
        "character_count": len(text)
    }

from career_engine import analyze_career_goal


def analyze_resume_career(branch, career, detected_skills):

    analysis = analyze_career_goal(
        branch,
        career,
        detected_skills
    )

    if not analysis:
        raise ValueError("Invalid career or engineering branch.")

    matched = analysis.get("matched", [])
    missing = analysis.get("missing", [])
    optional = analysis.get("optional_missing", [])

    suggestions = []

    if matched:
        suggestions.append(
            "Highlight your existing technical skills: "
            + ", ".join(matched) + "."
        )

        suggestions.append(
            "Include genuine projects demonstrating these skills."
        )

    if missing:
        suggestions.append(
            "Develop the following required skills: "
            + ", ".join(missing) + "."
        )

    if optional:
        suggestions.append(
            "Consider learning additional skills: "
            + ", ".join(optional) + "."
        )

    if not detected_skills:
        suggestions.append(
            "Add a technical skills section containing "
            "the skills you have actually learned."
        )

    suggestions.extend([
        "Include relevant academic projects and certifications.",
        "Describe your project contributions and achievements.",
        "Use clear headings and consistent resume formatting.",
        "Avoid mentioning skills you cannot demonstrate."
    ])

    return {
        "career": career,
        "branch": branch,
        "readiness": analysis.get("readiness", 0),
        "matched_skills": matched,
        "missing_skills": missing,
        "optional_skills": optional,
        "alternatives": analysis.get("alternatives", {}),
        "covered_groups": analysis.get("covered_groups", 0),
        "total_groups": analysis.get("total_groups", 0),
        "eligible": analysis.get("eligible", False),
        "suggestions": suggestions
    }