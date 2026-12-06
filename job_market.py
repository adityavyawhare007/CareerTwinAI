import csv
from pathlib import Path
from functools import lru_cache
from urllib.parse import urlencode

BASE = Path(__file__).resolve().parent / "dataset"
BLS = "https://www.bls.gov/emp/tables/occupational-projections-and-characteristics.htm"
PIB = "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2294658&lang=1&reg=22"

@lru_cache(maxsize=1)
def load_job_market():
    with (BASE / "job_market.csv").open(encoding="utf-8", newline="") as f:
        return {r["soc_code"]: r for r in csv.DictReader(f)}

@lru_cache(maxsize=1)
def career_codes():
    with (BASE / "branch_careers.csv").open(encoding="utf-8-sig", newline="") as f:
        return {(r["Engineering Branch"], r["Career"]): r["O*NET-SOC Code"] for r in csv.DictReader(f)}

def get_job_market(career, occupation_code):
    soc = occupation_code.split(".")[0]
    row = load_job_market().get(soc)
    outlook = "US occupational projection unavailable."
    if row:
        growth = float(row["growth_percent"])
        openings = round(float(row["annual_openings_thousands"]) * 1000)
        outlook = f"US SOC {soc}: {growth:+.1f}% projected employment change (2024-2034); about {openings:,} annual openings, including replacement needs."
    return {"career": career, "outlook": outlook, "source_url": BLS,
            "scope": "US occupational group, not Indian demand or a prediction for this exact career title. Historical projection vintage 2024-2034.",
            "india": "India: NCS reported over 17.68 lakh active vacancies across occupations on 15 July 2026. This is a dated nationwide portal figure, not a career-specific count.",
            "india_source": PIB,
            "demand": "Verified Indian career-specific demand unavailable.",
            "job_links": {"LinkedIn": "https://www.linkedin.com/jobs/search/?" + urlencode({"keywords": career, "location": "India"}), "Indeed": "https://in.indeed.com/jobs?" + urlencode({"q": career, "l": "India"}), "National Career Service": "https://www.ncs.gov.in/"}}

def market_for_report(branch, career):
    return get_job_market(career, career_codes().get((branch, career), ""))
