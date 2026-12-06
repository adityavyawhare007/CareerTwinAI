from password_security import hash_password, verify_password

from salary_data import get_salary, compare_salaries
from job_market import market_for_report
from io import BytesIO
from career_engine import get_branches, get_branch_data, recommend_careers, get_career_skills, analyze_career_goal
from learning_engine import generate_roadmap, generate_courses, generate_projects
import sqlite3
import os
import re

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    send_file
)

from pdf_generator import generate_report

from database_config import DATABASE, connect_database, database_connection

app = Flask(__name__)

from security_config import configure_security
configure_security(app)

from session_config import configure_sessions
configure_sessions(app)


# ===========================================
# Career Information Database
# ===========================================

career_info = {

    "Machine Learning Engineer": {
        "description": "Designs intelligent AI systems and predictive models using Python, Machine Learning and Data Science.",
        "salary": "₹8 LPA - ₹18 LPA",
        "skills": ["Python","Machine Learning","Statistics","SQL"],
        "courses": ["Python Advanced","Machine Learning","Data Science"]
    },

    "Software Engineer": {
        "description": "Develops software applications using programming languages and algorithms.",
        "salary": "₹6 LPA - ₹15 LPA",
        "skills": ["Java","Python","Git","OOP"],
        "courses": ["Java Programming","Data Structures","Software Engineering"]
    },

    "Web Developer": {
        "description": "Builds responsive websites and web applications.",
        "salary": "₹4 LPA - ₹10 LPA",
        "skills": ["HTML","CSS","JavaScript","React"],
        "courses": ["Frontend Development","JavaScript","React"]
    },

    "Database Administrator": {
        "description": "Manages databases and improves performance.",
        "salary": "₹5 LPA - ₹12 LPA",
        "skills": ["SQL","Oracle","Database Design","Backup"],
        "courses": ["SQL","Oracle Database","Database Administration"]
    },

    "Data Analyst": {
        "description": "Analyzes business data for better decision making.",
        "salary": "₹6 LPA - ₹14 LPA",
        "skills": ["Python","Excel","Power BI","SQL"],
        "courses": ["Data Analysis","Power BI","Python"]
    },

    "Cyber Security Analyst": {
        "description": "Protects systems from cyber attacks.",
        "salary": "₹6 LPA - ₹16 LPA",
        "skills": ["Network Security","Ethical Hacking","Linux","Cyber Security"],
        "courses": ["Cyber Security","CEH Basics","Network Security"]
    },

    "Network Engineer": {
        "description": "Designs and manages computer networks.",
        "salary": "₹5 LPA - ₹11 LPA",
        "skills": ["Networking","Cisco","Routing","Switching"],
        "courses": ["CCNA","Networking","Network Security"]
    },

    "Cloud Engineer": {
        "description": "Develops cloud infrastructure.",
        "salary": "₹8 LPA - ₹20 LPA",
        "skills": ["AWS","Azure","Linux","Docker"],
        "courses": ["AWS Cloud","Azure Fundamentals","Docker"]
    },

    "QA Engineer": {
        "description": "Tests software quality.",
        "salary": "₹4 LPA - ₹9 LPA",
        "skills": ["Testing","Selenium","Automation","Bug Tracking"],
        "courses": ["Software Testing","Selenium","Automation Testing"]
    },

    "UI UX Designer": {
        "description": "Designs attractive user interfaces.",
        "salary": "₹5 LPA - ₹12 LPA",
        "skills": ["Figma","Adobe XD","UI Design","UX Research"],
        "courses": ["UI Design","Figma","UX Design"]
    }

}

career_skill_gap = {

    "Machine Learning Engineer":{

        "strengths":[
            "Python",
            "Problem Solving",
            "Artificial Intelligence"
        ],

        "missing":[
            "Statistics",
            "NumPy",
            "Pandas",
            "TensorFlow"
        ],

        "recommendation":
        "Improve your Statistics and TensorFlow knowledge before applying for Machine Learning roles."

    },

    "Software Engineer":{

        "strengths":[
            "Programming",
            "Java",
            "Problem Solving"
        ],

        "missing":[
            "Data Structures",
            "Algorithms",
            "Git",
            "System Design"
        ],

        "recommendation":
        "Practice Data Structures and Git to become a stronger Software Engineer."

    },

    "Web Developer":{

        "strengths":[
            "HTML",
            "CSS",
            "JavaScript"
        ],

        "missing":[
            "React",
            "Node.js",
            "REST API",
            "MongoDB"
        ],

        "recommendation":
        "Learn React and Node.js to become a Full Stack Web Developer."

    },

    "Data Analyst":{

        "strengths":[
            "SQL",
            "Excel",
            "Python"
        ],

        "missing":[
            "Power BI",
            "Statistics",
            "Pandas",
            "Visualization"
        ],

        "recommendation":
        "Focus on Power BI and Statistics to become an industry-ready Data Analyst."

    }

}

career_roadmap = {

    "Machine Learning Engineer":[

        "Python Advanced",
        "Statistics",
        "NumPy & Pandas",
        "Machine Learning",
        "TensorFlow",
        "Build 3 ML Projects",
        "Apply for Internship"

    ],

    "Software Engineer":[

        "Java Advanced",
        "Data Structures",
        "Algorithms",
        "Git & GitHub",
        "System Design",
        "Build Full Stack Project",
        "Apply for Internship"

    ],

    "Web Developer":[

        "HTML & CSS",
        "JavaScript",
        "React",
        "Node.js",
        "MongoDB",
        "Build Portfolio Website",
        "Apply for Internship"

    ],

    "Data Analyst":[

        "Excel",
        "SQL",
        "Python",
        "Power BI",
        "Statistics",
        "Dashboard Project",
        "Apply for Internship"

    ]

}

def create_database():

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(

        id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        mobile TEXT NOT NULL,
        education TEXT NOT NULL,
        password TEXT NOT NULL

    )
    """)

    connection.commit()
    cursor.execute("""

CREATE TABLE IF NOT EXISTS prediction_history(

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    email TEXT,

    career TEXT,

    confidence REAL,

    prediction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)

""")

    connection.commit()
    connection.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login",methods=["GET","POST"])
def login():

    if request.method=="POST":

        email=request.form["email"]
        password=request.form["password"]

        connection=connect_database()
        cursor=connection.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        )

        user=cursor.fetchone()

        connection.close()

        if user and verify_password(user[5], password):

            session.clear()

            session["user"] = user[1]
            session["email"] = user[2]
            app.session_interface.regenerate(session)

            return redirect(url_for("dashboard"))

        return render_template(
            "login.html",
            error="Invalid Email or Password!"
        )

    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        full_name = request.form["full_name"]
        email = request.form["email"]
        mobile = request.form["mobile"]
        education = request.form["education"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        # ==========================
        # Full Name Validation
        # ==========================

        if not re.fullmatch(r"[A-Za-z ]{3,50}", full_name):

            return render_template(
                "register.html",
                error="Full Name should contain only letters and spaces."
            )

        # ==========================
        # Mobile Validation
        # ==========================

        if not re.fullmatch(r"\d{10}", mobile):

            return render_template(
                "register.html",
                error="Mobile Number must contain exactly 10 digits."
            )

        # ==========================
        # Password Strength Validation
        # ==========================

        if not re.fullmatch(
            r"^(?=.*[A-Z])(?=.*\d).{8,}$",
            password
        ):

            return render_template(
    "register.html",
error="Weak password! Use 8+ characters, 1 uppercase letter & 1 number."
)

        # ==========================
        # Confirm Password Validation
        # ==========================

        if password != confirm_password:

            return render_template(
                "register.html",
                error="Passwords do not match!"
            )

        connection = connect_database()
        cursor = connection.cursor()

        try:

            cursor.execute("""
                INSERT INTO users
                (full_name, email, mobile, education, password)
                VALUES (?, ?, ?, ?, ?)
            """,
            (full_name, email, mobile, education, hash_password(password)))

            connection.commit()

        except sqlite3.IntegrityError:

            connection.close()

            return render_template(
                "register.html",
                error="Email already exists!"
            )

        connection.close()

        return redirect(url_for("login"))

    return render_template("register.html")

@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect(url_for("login"))

    connection = connect_database()

    cursor = connection.cursor()

    cursor.execute(

        """
        SELECT COUNT(*)
        FROM prediction_history
        WHERE email=?
        """,

        (session["email"],)

    )

    total_predictions = cursor.fetchone()[0]

    cursor.execute(

        """
        SELECT career, confidence

        FROM prediction_history

        WHERE email=?

        ORDER BY prediction_date DESC, id DESC

        LIMIT 1
        """,

        (session["email"],)

    )

    latest = cursor.fetchone()

    connection.close()

    if latest:

        latest_career = latest[0]
        latest_confidence = latest[1]

    else:

        latest_career = "No Prediction Yet"
        latest_confidence = 0

    return render_template(

        "dashboard.html",

        user=session["user"],

        total_predictions=total_predictions,

        latest_career=latest_career,

        latest_confidence=latest_confidence

    )


def assessment_page(error=None):
    branch_data = {branch: get_branch_data(branch) for branch in get_branches()}
    return render_template("prediction.html", branch_data=branch_data, error=error)


@app.route("/prediction")
def prediction():
    if "user" not in session:
        return redirect(url_for("login"))
    return assessment_page()




def beginner_learning_data(report):

    goal = report.get("goal_analysis")

    if not goal:
        return [], [], []

    learning_report = dict(
        report,
        career=goal["career"],
        goal=goal["career"],
        goal_analysis=None,
        strengths=goal["matched"],
        missing=goal["missing"],
        optional=goal["optional_missing"],
        alternatives=goal["alternatives"]
    )

    return (
        generate_courses(learning_report),
        generate_roadmap(learning_report),
        generate_projects(learning_report)
    )


def render_beginner_guidance(report):

    courses_data, roadmap_data, projects_data = beginner_learning_data(report)

    return render_template(
        "beginner_guidance.html",
        name=report["name"],
        branch=report["branch"],
        goal_analysis=report.get("goal_analysis"),
        courses=courses_data,
        roadmap=roadmap_data,
        projects=projects_data,
        available_skills=report["available_skills"]
    )


@app.route("/predict", methods=["POST"])
def predict():
    if "user" not in session:
        return redirect(url_for("login"))

    branch = request.form.get("branch", "")
    if branch not in get_branches():
        return assessment_page("Please select a valid engineering branch."), 400
    data = get_branch_data(branch)
    try:
        percentage = float(request.form.get("percentage", ""))
        if not 0 <= percentage <= 100:
            raise ValueError()
    except ValueError:
        return assessment_page("Enter a percentage between 0 and 100."), 400

    selected = request.form.getlist("technical_skills")
    if any(skill not in data["skills"] for skill in selected):
        return assessment_page("Invalid technical skill selection."), 400
    other = request.form.get("other_skills", "")
    if len(other) > 300:
        return assessment_page("Other skills must be within 300 characters."), 400
    selected += [skill.strip() for skill in other.split(",") if skill.strip()]
    goal = request.form.get("career_goal", "")
    if goal and goal not in data["careers"]:
        return assessment_page("Invalid career goal."), 400
    if any(request.form.get(field, "") and request.form.get(field) not in data[key] for field,key in [("interest","interests"),("favorite_subject","subjects")]):
        return assessment_page("Invalid subject or interest."), 400
    results = recommend_careers(branch, selected, top_n=3, career_goal=goal,
        interest=request.form.get("interest", ""), favorite_subject=request.form.get("favorite_subject", ""),
        technical_skill_level=request.form.get("technical_skill_level", ""), experience=request.form.get("experience", ""))
    goal_analysis = analyze_career_goal(branch, goal, selected)

    if not results:
        session.pop("report", None)

        session["beginner_report"] = dict(
            name=request.form.get("full_name", "").strip() or session["user"],
            branch=branch,
            goal=goal,
            goal_analysis=goal_analysis,
            interest=request.form.get("interest", ""),
            favorite_subject=request.form.get("favorite_subject", ""),
            technical_skill_level=request.form.get("technical_skill_level", ""),
            experience=request.form.get("experience", ""),
            available_skills=data["skills"][:8]
        )

        guidance_courses = []
        guidance_roadmap = []
        guidance_projects = []

        if goal_analysis:
            guidance_report = dict(
                career=goal,
                branch=branch,
                goal=goal,
                goal_analysis=None,
                strengths=goal_analysis["matched"],
                missing=goal_analysis["missing"],
                optional=goal_analysis["optional_missing"],
                alternatives=goal_analysis["alternatives"],
                interest=request.form.get("interest", ""),
                favorite_subject=request.form.get("favorite_subject", ""),
                technical_skill_level=request.form.get("technical_skill_level", ""),
                experience=request.form.get("experience", "")
            )

            guidance_courses = generate_courses(guidance_report)
            guidance_roadmap = generate_roadmap(guidance_report)
            guidance_projects = generate_projects(guidance_report)

        return render_template(
            "beginner_guidance.html",
            name=request.form.get("full_name", "").strip() or session["user"],
            branch=branch,
            goal_analysis=goal_analysis,
            courses=guidance_courses,
            roadmap=guidance_roadmap,
            projects=guidance_projects,
            available_skills=data["skills"][:8]
        )

    best = results[0]
    career = best["Career"]
    confidence = best["Skill Readiness"]

    recommended_analysis = analyze_career_goal(
        branch, career, selected
    )
    top3 = [{"career": item["Career"], "score": item["Skill Readiness"]} for item in results]
    skills = get_career_skills(best["Career Code"], career, branch)
    missing = best["Missing Skills"]
    strengths = best["Matched Skills"]
    courses = ["Learn " + skill for skill in missing[:5]]
    if not courses:
        courses = ["Advanced practice in " + career]
    roadmap = ["Learn " + skill for skill in missing] + ["Complete a relevant practice project", "Build a portfolio", "Explore suitable internships"]
    recommendation = ("Focus on " + ", ".join(missing[:3]) + "." if missing else "Practice your existing skills through projects.")
    skill_map = {"Beginner": 45, "Average": 65, "Good": 80, "Excellent": 95}
    skill_analysis = [{"name": label, "score": skill_map.get(request.form.get(field), 65)} for field, label in [("technical_skill_level", "Technical Skills"), ("communication", "Communication"), ("problem_solving", "Problem Solving"), ("teamwork", "Teamwork"), ("leadership", "Leadership")]]
    report = dict(name=request.form.get("full_name", "").strip() or session["user"], career=career, confidence=confidence,
                  description=best["Description"], official_title=best["Official Title"], salary=get_salary(branch, career),
                  salary_comparison=compare_salaries(branch, career, goal),
                  skills=skills, courses=courses, top3=top3, roadmap=roadmap,
                  skill_analysis=skill_analysis, strengths=strengths, missing=missing,
                  recommendation=recommendation, goal=goal or "Not decided", branch=branch,
                  readiness=best["Skill Readiness"], skill_match=best["Match Score"], alternatives=best["Alternative Skills"], optional=recommended_analysis["optional_missing"],
                  reason=("Limited skill evidence: treat this as an exploratory suggestion, not a strong recommendation. " if confidence < 65 else "") + f"Matched {len(strengths)} listed skills; covered {best['Covered Groups']} of {best['Total Groups']} core skill groups. " + ("Matches your selected career goal." if goal == career else "Ranked using skills, career preference, subject and interest."))
    
    
    
    
    report["goal_analysis"] = goal_analysis
    report["optional_known"] = recommended_analysis["optional_known"]
    report["covered_groups"] = best["Covered Groups"]
    report["total_groups"] = best["Total Groups"]

    report.update({
        "interest": request.form.get("interest", ""),
        "favorite_subject": request.form.get("favorite_subject", ""),
        "technical_skill_level": request.form.get("technical_skill_level", ""),
        "experience": request.form.get("experience", "")
    })




    with database_connection() as connection:
        connection.execute("INSERT INTO prediction_history (email, career, confidence) VALUES (?, ?, ?)", (session["email"], career, confidence))
    session.pop("beginner_report", None)
    session["report"] = report
    return render_template("result.html", market=market_for_report(branch, career), learning_courses=generate_courses(report), learning_roadmap=generate_roadmap(report), learning_projects=generate_projects(report), **report)


@app.route("/download-report")
def download_report():

    if "user" not in session:
        return redirect(url_for("login"))
    if "beginner_report" in session:
        from pdf_generator import generate_beginner_report

        report = session["beginner_report"]

        courses_data, roadmap_data, projects_data = beginner_learning_data(report)

        buffer = BytesIO()

        generate_beginner_report(
            buffer,
            report,
            courses_data,
            roadmap_data,
            projects_data
        )

        buffer.seek(0)

        return send_file(
            buffer,
            mimetype="application/pdf",
            as_attachment=True,
            download_name="CareerTwinAI_Beginner_Guidance.pdf"
        )

    if "readiness" not in session.get("report", {}):
        return redirect(url_for("prediction"))
    buffer = BytesIO()
    generate_report(buffer, **session["report"])
    buffer.seek(0)
    return send_file(buffer, mimetype="application/pdf", as_attachment=True, download_name="CareerTwinAI_Report.pdf")

@app.route("/history")
def history():

    if "user" not in session:

        return redirect(url_for("login"))

    connection = connect_database()

    cursor = connection.cursor()

    cursor.execute(

    """
    SELECT career,
           confidence,
           prediction_date

    FROM prediction_history

    WHERE email=?

    ORDER BY prediction_date DESC, id DESC
    """,

    (session["email"],)

)

    history = cursor.fetchall()

    connection.close()

    return render_template(

        "history.html",

        history=history

    )

@app.route("/roadmap")
def roadmap():

    if "user" not in session:
        return redirect(url_for("login"))

    if "beginner_report" in session:
        return render_beginner_guidance(
            session["beginner_report"]
        )

    if "report" not in session:
        return redirect(url_for("prediction"))

    report = session["report"]

    return render_template(
        "roadmap.html",
        roadmap=generate_roadmap(report),
        career=report["career"]
    )


@app.route("/courses")
def courses():

    if "user" not in session:
        return redirect(url_for("login"))

    if "beginner_report" in session:
        return render_beginner_guidance(
            session["beginner_report"]
        )

    if "report" not in session:
        return redirect(url_for("prediction"))

    report = session["report"]

    return render_template(
        "courses.html",
        courses=generate_courses(report),
        career=report["career"]
    )


@app.route("/projects")
def projects():

    if "user" not in session:
        return redirect(url_for("login"))

    if "beginner_report" in session:
        return render_beginner_guidance(
            session["beginner_report"]
        )

    if "report" not in session:
        return redirect(url_for("prediction"))

    report = session["report"]

    return render_template(
        "projects.html",
        projects=generate_projects(report),
        career=report["career"]
    )



@app.route("/skill-analysis")
def skill_analysis():

    if "user" not in session:
        return redirect(url_for("login"))

    if "report" not in session:

        return redirect(url_for("prediction"))

    skills = session["report"]["skill_analysis"]

    return render_template(

        "skill_analysis.html",

        skills=skills

    )

@app.route("/profile")
def profile():

    if "user" not in session:
        return redirect(url_for("login"))

    connection = connect_database()

    cursor = connection.cursor()

    cursor.execute(

        """
        SELECT full_name,
               email,
               mobile,
               education

        FROM users

        WHERE email=?
        """,

        (session["email"],)

    )

    user = cursor.fetchone()

    connection.close()

    return render_template(

        "profile.html",

        user=user

    )

@app.route("/settings")
def settings():

    if "user" not in session:
        return redirect(url_for("login"))

    return render_template("settings.html")

@app.route("/logout", methods=["POST"])
def logout():

    session.clear()

    return redirect(url_for("login"))



from resume_routes import resume_bp

app.register_blueprint(resume_bp)


from chatbot_routes import chatbot_bp
app.register_blueprint(chatbot_bp)

create_database()

from password_security import migrate_passwords
migrate_passwords(DATABASE)

from admin_security import initialize_admin_security, is_admin

initialize_admin_security()

app.jinja_env.globals["is_admin"] = is_admin

from admin_routes import admin_bp
app.register_blueprint(admin_bp)

from authentication_security import configure_authentication_security
configure_authentication_security(app)


# User Feedback System
from feedback_routes import feedback_bp, initialize_feedback

initialize_feedback()
app.register_blueprint(feedback_bp)

if __name__ == "__main__":


    app.run(debug=False)