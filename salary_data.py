import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

ADECCO_URL = (
    "https://www.adecco.com/en-in/-/media/project/"
    "adecco/adeccoin/image/employer/salary-guide/"
    "adecco%20india%20salary%20guid-2026.pdf"
)

# Career: entry minimum, entry maximum,
# experienced minimum, experienced maximum,
# source PDF page, sector

ROLE_SALARIES = {
    "Software Engineer": (6, 12, 12, 25, 35, "Information Technology"),
    "Frontend Developer": (5, 10, 10, 20, 39, "AI & Digital Technology"),
    "Data Scientist": (6, 15, 15, 35, 51, "GCC"),
    "Design Engineer": (4.5, 9, 9, 18, 27, "Engineering"),
    "Mechanical Engineer": (4, 8, 8, 16, 37, "Manufacturing"),
    "Electrical Engineer": (4, 8, 8, 16, 37, "Manufacturing"),
    "Quality Engineer": (4, 8, 8, 16, 37, "Manufacturing")
}


def format_range(low, high):
    return f"INR {float(low):g}-{float(high):g} LPA"


def get_salary_details(branch, career):

    if career in ROLE_SALARIES and False:

        low, high, exp_low, exp_high, page, sector = (
            ROLE_SALARIES[career]
        )

        return {
            "career": career,
            "available": True,
            "benchmark_type": "Role-specific benchmark",
            "sector": sector,
            "country": "India",
            "entry_label": "0-3 Years",
            "entry_salary": format_range(low, high),
            "experienced_label": "3-7 Years",
            "experienced_salary": format_range(
                exp_low, exp_high
            ),
            "source": "Adecco India Salary Guide 2026",
            "period": "2026",
            "source_url": f"{ADECCO_URL}#page={page}"
        }

    path = BASE_DIR / "dataset" / "career_salaries.csv"

    try:

        with path.open(
            encoding="utf-8-sig",
            newline=""
        ) as file:

            for row in csv.DictReader(file):

                if (
                    row["branch"] == branch
                    and row["career"] == career
                ):

                    return {
                        "career": career,
                        "available": True,
                        "benchmark_type": "Sector benchmark",
                        "sector": row["sector"],
                        "country": "India",
                        "entry_label": "0-3 Years",
                        "entry_salary": format_range(
                            row["entry_min"],
                            row["entry_max"]
                        ),
                        "experienced_label": "4-6 Years",
                        "experienced_salary": format_range(
                            row["experienced_min"],
                            row["experienced_max"]
                        ),
                        "source": "Foundit Salary Trends",
                        "period": row["period"],
                        "source_url": row["source_url"]
                    }

    except (OSError, ValueError, KeyError):
        pass

    return {
        "career": career,
        "available": False,
        "benchmark_type": "Unavailable",
        "country": "India"
    }


def get_salary(branch, career):

    data = get_salary_details(branch, career)

    if not data["available"]:
        return "Salary benchmark unavailable."

    return (
        f'{data["entry_label"]}: '
        f'{data["entry_salary"]}\n'
        f'{data["experienced_label"]}: '
        f'{data["experienced_salary"]}\n'
        f'Benchmark: {data["benchmark_type"]}\n'
        f'Sector: {data["sector"]}\n'
        f'Source: {data["source"]} ({data["period"]})'
    )


def compare_salaries(branch, recommended, preferred=None):

    result = {
        "recommended": get_salary_details(
            branch, recommended
        ),
        "preferred": None
    }

    if preferred and preferred != "Not decided":

        result["preferred"] = get_salary_details(
            branch, preferred
        )

    return result