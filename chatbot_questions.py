from functools import lru_cache

from career_engine import get_branches, get_branch_data


CAREER_QUESTIONS = {

    "Career Opportunities": [
        ("overview", "What does a {career} do?"),
        ("responsibilities", "What are the responsibilities of a {career}?"),
        ("requirements", "How can I become a {career}?")
    ],

    "Technical Skills": [
        ("core_skills", "What skills are required for a {career}?"),
        ("optional_skills", "What additional skills should a {career} learn?"),
        ("beginner_skills", "Which skills should I learn first for {career}?")
    ],

    "Salary and Job Market": [
        ("salary", "What is the salary benchmark for a {career}?"),
        ("entry_salary", "What is the entry-level salary benchmark for a {career}?"),
        ("experienced_salary", "What is the experienced salary benchmark for a {career}?"),
        ("job_market", "What is the job market outlook for a {career}?")
    ],

    "Courses and Certifications": [
        ("courses", "Which courses should I complete for {career}?"),
        ("certifications", "How should I choose certifications for {career}?")
    ],

    "Learning Roadmaps": [
        ("roadmap", "Show me the learning roadmap for {career}."),
        ("beginner_roadmap", "How should a beginner prepare for {career}?")
    ],

    "Projects and Portfolio": [
        ("projects", "Suggest projects for a {career}."),
        ("portfolio", "How can I build a portfolio for {career}?")
    ],

    "Internship Opportunities": [
        ("internship", "How can I prepare for a {career} internship?"),
        ("internship_skills", "Which skills should I demonstrate when applying for a {career} internship?")
    ],

    "Placement Preparation": [
        ("placement", "How can I prepare for a {career} placement?"),
        ("placement_skills", "What should I practice before applying for {career}?")
    ],

    "Technical Interview Questions": [
        ("technical_topics", "Which technical interview topics should a {career} prepare?"),
        ("technical_practice", "Suggest technical interview practice questions for {career}.")
    ],

    "Resume Improvement": [
        ("resume_skills", "Which skills should I highlight in a {career} resume?"),
        ("resume_projects", "Which projects should I include in a {career} resume?")
    ],

    "Career Development": [
        ("career_growth", "How can I improve my skills as a {career}?"),
        ("career_readiness", "How can I check my readiness for {career}?")
    ]
}


BRANCH_QUESTIONS = {

    "Career Opportunities": [
        ("branch_careers", "What career opportunities are available in {branch}?"),
        ("choose_career", "How can I choose a suitable career in {branch}?"),
        ("beginner_career", "How should a beginner explore careers in {branch}?"),
        ("career_change", "How can I change my career within {branch}?")
    ],

    "Technical Skills": [
        ("branch_skills", "Which technical skills are available in {branch}?"),
        ("branch_subjects", "Which subjects are important in {branch}?"),
        ("branch_interests", "Which technical interests can I explore in {branch}?"),
        ("skill_improvement", "How can I improve my technical skills?")
    ],

    "Higher Education": [
        ("higher_education", "What can I study after completing a diploma in {branch}?"),
        ("degree", "What are the benefits of pursuing a degree?"),
        ("job_or_degree", "How should I decide between a job and higher education?"),
        ("higher_education_preparation", "How can I prepare for higher education?")
    ],

    "Emerging Technologies": [
        ("emerging_technology", "Which emerging technologies are relevant to {branch}?"),
        ("technology_learning", "How can I keep up with new technologies?"),
        ("ai_impact", "How can artificial intelligence affect engineering careers?"),
        ("automation_impact", "How can automation affect future engineering careers?")
    ],

    "HR Interview Questions": [
        ("hr_introduction", "How should I introduce myself in an interview?"),
        ("hr_strengths", "How should I explain my strengths?"),
        ("hr_weaknesses", "How should I explain my weaknesses?"),
        ("hr_hire", "How should I answer: Why should we hire you?"),
        ("hr_goal", "How should I explain my career goals?"),
        ("hr_teamwork", "How should I answer questions about teamwork?"),
        ("hr_failure", "How should I explain a mistake or failure?"),
        ("hr_pressure", "How should I answer questions about working under pressure?"),
        ("hr_salary", "How should I answer salary expectation questions?"),
        ("hr_questions", "What questions can I ask an interviewer?")
    ],

    "Resume Improvement": [
        ("resume_format", "How should a fresher prepare a resume?"),
        ("resume_mistakes", "What common resume mistakes should I avoid?"),
        ("resume_experience", "How can I prepare a resume without work experience?"),
        ("resume_ats", "What is an Applicant Tracking System (ATS)?"),
        ("resume_length", "How long should a fresher resume be?")
    ],

    "Career Development": [
        ("communication", "How can I improve my communication skills?"),
        ("problem_solving", "How can I improve my problem-solving skills?"),
        ("teamwork", "How can I improve my teamwork skills?"),
        ("leadership", "How can I develop leadership skills?"),
        ("time_management", "How can I improve my time management?"),
        ("professional_profile", "How can I build a professional online profile?")
    ],

    "Internship Opportunities": [
        ("find_internship", "How can I find suitable internships?"),
        ("internship_resume", "How can I prepare a resume for internships?"),
        ("internship_importance", "Why are internships important?"),
        ("internship_safety", "How can I identify suspicious internship offers?")
    ],

    "Placement Preparation": [
        ("placement_process", "What are the common stages of campus placement?"),
        ("aptitude", "How can I prepare for aptitude tests?"),
        ("group_discussion", "How can I prepare for group discussions?"),
        ("mock_interview", "How can I practice mock interviews?"),
        ("placement_documents", "Which documents may be required during placement?")
    ],

    "My Career Assessment": [
        ("my_assessment", "What is my recommended career?"),
        ("my_readiness", "What is my career readiness score?"),
        ("my_strengths", "What are my matched technical skills?"),
        ("my_missing", "Which skills am I missing?"),
        ("my_top3", "What are my top three recommended careers?"),
        ("my_goal", "How ready am I for my preferred career?"),
        ("my_resume", "What are my resume analysis results?"),
        ("my_resume_skills", "Which skills were confirmed in my resume?"),
        ("my_resume_careers", "Which careers were recommended from my resume?")
    ],

    "About CareerTwinAI": [
        ("system_overview", "What is CareerTwinAI?"),
        ("system_working", "How does CareerTwinAI work?"),
        ("system_ml", "How is Machine Learning used in CareerTwinAI?"),
        ("system_readiness", "How is career readiness calculated?"),
        ("system_salary", "Where does CareerTwinAI obtain salary information?"),
        ("system_market", "Where does CareerTwinAI obtain job market information?"),
        ("system_resume", "How does CareerTwinAI analyze resumes?"),
        ("system_technology", "Which technologies are used in CareerTwinAI?"),
        ("system_limitations", "What are the limitations of CareerTwinAI?"),
        ("system_future", "What is the future scope of CareerTwinAI?")
    ]
}


@lru_cache(maxsize=12)
def get_question_bank(branch):

    if branch not in get_branches():
        raise ValueError("Invalid engineering branch.")

    data = get_branch_data(branch)

    bank = {}
    counter = 0

    def add_question(category, intent, question, career=None, other=None):

        nonlocal counter

        counter += 1

        bank.setdefault(category, []).append({
            "id": f"Q{counter:04d}",
            "question": question,
            "intent": intent,
            "branch": branch,
            "career": career,
            "other_career": other
        })

    for category, questions in BRANCH_QUESTIONS.items():

        for intent, template in questions:

            add_question(
                category,
                intent,
                template.format(branch=branch)
            )

    for category, questions in CAREER_QUESTIONS.items():

        for career in data["careers"]:

            for intent, template in questions:

                add_question(
                    category,
                    intent,
                    template.format(career=career),
                    career=career
                )

    career_list = data["careers"]

    for index, career in enumerate(career_list):

        for other in career_list[index + 1:]:

            add_question(
                "Career Comparisons",
                "compare",
                f"What is the difference between {career} and {other}?",
                career=career,
                other=other
            )

    add_question(
        "Other Question / Query",
        "custom",
        "I want to ask another question."
    )

    return bank


def get_question(branch, question_id):

    bank = get_question_bank(branch)

    for questions in bank.values():

        for question in questions:

            if question["id"] == question_id:
                return question

    return None


def get_question_statistics():

    statistics = []

    for branch in get_branches():

        bank = get_question_bank(branch)

        total = sum(
            len(questions)
            for questions in bank.values()
        ) - 1

        statistics.append({
            "branch": branch,
            "categories": len(bank) - 1,
            "questions": total
        })

    return statistics