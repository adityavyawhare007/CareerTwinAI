import pandas as pd
import re
from pathlib import Path
from career_profiles import CAREER_PROFILES
from ml_engine import get_ml_scores

DATASET = Path(__file__).resolve().parent / 'dataset'

careers = pd.read_csv(DATASET / 'branch_careers.csv').fillna('')
branch_skills = pd.read_csv(DATASET / 'branch_skills.csv')
subjects = pd.read_csv(DATASET / 'branch_subjects.csv')
interests = pd.read_csv(DATASET / 'branch_interests.csv')
official_skills = pd.read_csv(DATASET / 'career_skills.csv')

ALIASES = {
    'js': 'javascript',
    'py': 'python',
    'ml': 'machine learning',
    'dl': 'deep learning',
    'nlp': 'natural language processing',
    'ms excel': 'excel',
    'autodesk autocad': 'autocad',
    'programmable logic controller': 'plc',
    'internet of things': 'iot',
    'robot operating system': 'ros',
    'materials science': 'material science',
    'staad pro': 'staad.pro',
    'sklearn': 'scikit-learn',
    'amazon web services': 'aws',
    'microsoft azure': 'azure'
}


def normalize(skill):
    skill = re.sub(r'\s+', ' ', str(skill).strip().lower())
    return ALIASES.get(skill, skill)


def get_branches():
    return careers['Engineering Branch'].unique().tolist()


def get_branch_data(branch):

    data = {
        key: frame.loc[
            frame["Engineering Branch"] == branch, col
        ].tolist()
        for key, frame, col in [
            ("skills", branch_skills, "Skill"),
            ("subjects", subjects, "Subject"),
            ("interests", interests, "Interest"),
            ("careers", careers, "Career")
        ]
    }

    expanded = {
        normalize(skill): skill
        for skill in data["skills"]
    }

    rows = careers[
        careers["Engineering Branch"] == branch
    ]

    for _, row in rows.iterrows():

        profile = get_career_skills(
            row["O*NET-SOC Code"],
            row["Career"],
            branch
        )

        for skill in profile:
            expanded.setdefault(normalize(skill), skill)

    data["skills"] = list(expanded.values())

    return data



def get_career_skills(code, title=None, branch=None):
    profile = CAREER_PROFILES.get(code, '')

    if title is not None:
        rows = careers[
            (careers['O*NET-SOC Code'] == code)
            & (careers['Career'] == title)
        ]

        if branch is not None:
            rows = rows[
                rows['Engineering Branch'] == branch
            ]

        if not rows.empty and rows.iloc[0].get('Role Skills', ''):
            profile = rows.iloc[0]['Role Skills']

    skills = [
        s.strip()
        for s in profile.split(',')
        if s.strip()
    ]

    extras = {
        'Fuel Cell Engineer': ['Fuel Cells'],
        'Wind Energy Engineer': ['Wind Energy'],
        'Solar Energy Engineer': ['Solar Energy'],
        'Transportation Engineer': ['Transportation Engineering'],
        'Water Resources Engineer': ['Hydrology'],
        'Water Treatment Engineer': ['Water Treatment'],
        'Data Warehouse Specialist': ['Data Warehousing'],
        'Embedded Systems Engineer': ['Embedded Systems']
    }

    if title == 'Data Analyst':
        extras[title] = ['Power BI', 'Tableau']

    skills.extend(
        x for x in extras.get(title, [])
        if x not in skills
    )

    if title == 'Structural Engineer' and 'AutoCAD' not in skills:
        skills.append('AutoCAD')

    return skills


TOPICS = [
    'software development|software engineering|programming|python|java|c++|git|data structures|software engineer|software developer',

    'web development|web technology|html|css|javascript|react|web developer|frontend|backend|full stack',

    'cyber security|information security|network security|security analysis|security monitoring|cryptography|incident response|digital forensics|firewalls|security auditing',

    'networking|computer networks|network engineer|networking|wireshark|communication systems',

    'cloud computing|cloud engineer|aws|azure|docker|devops',

    'database management|database administrator|sql|database design|data engineer',

    'artificial intelligence|machine learning|deep learning|ai research|computer vision|natural language processing|tensorflow|pytorch|scikit-learn',

    'data science|data analysis|business intelligence|data visualization|statistics|excel|power bi|tableau|pandas',

    'software testing|qa engineer|software tester|selenium',

    'structural engineering|structural design|structural analysis|staad.pro|etabs|concrete technology',

    'building design|construction|building construction|construction management|revit|autocad|project planning',

    'machine design|product design|solidworks|catia|creo|engineering drawing',

    'manufacturing|manufacturing processes|cnc programming|cad/cam|quality control|smart manufacturing',

    'industrial automation|robotics|mechatronics|plc|scada|ros|robot programming|control systems|sensors',

    'power generation|power distribution|power systems|electrical machines|etap|renewable energy',

    'embedded systems|hardware development|electronics design|microcontrollers|pcb design|embedded c|arduino|iot',

    'chemical processing|chemical process technology|process design|process simulation|process control|aspen hysys|aspen plus',

    'vehicle design|automobile design|automobile technology|vehicle maintenance|vehicle diagnostics|engine technology|automotive electronics|electric vehicles'
]


def topic_fit(value, title, required):
    if not value:
        return 50

    value = normalize(value)

    words = {
        normalize(s) for s in required
    } | {normalize(title)}

    if value in words:
        return 100

    for group in TOPICS:
        terms = set(group.split('|'))

        if value in terms and words & terms:
            return 100

    return 0


ALTERNATIVES = [
    ('Java', 'Python', 'C++', 'C'),
    ('Python', 'R'),
    ('Java', 'Kotlin'),
    ('TensorFlow', 'PyTorch', 'Keras'),
    ('AWS', 'Azure'),
    ('Power BI', 'Tableau'),
    ('SolidWorks', 'CATIA', 'Creo'),
    ('STAAD.Pro', 'ETABS'),
    ('Proteus', 'Multisim'),
    ('Aspen HYSYS', 'Aspen Plus')
]


OPTIONAL = {
    'Software Engineer': {
        'docker', 'system design', 'sql'
    },

    'Computer Programmer': {
        'sql'
    },

    'Data Scientist': {
        'opencv',
        'computer vision',
        'natural language processing',
        'deep learning'
    },

    'Mechanical Engineer': {
        'autocad'
    }
}


def profile_groups(code, title, branch):
    profile = get_career_skills(code, title, branch)

    optional = [
        s for s in profile
        if normalize(s) in OPTIONAL.get(title, set())
    ]

    remaining = [
        s for s in profile
        if s not in optional
    ]

    groups = []

    for alternatives in ALTERNATIVES:

        if alternatives == ALTERNATIVES[0] and title in {
            'Mobile App Developer',
            'Data Scientist',
            'Statistician',
            'Robotics Engineer',
            'Robot Programmer'
        }:
            continue

        if alternatives == ALTERNATIVES[0] and title not in {
            'Software Engineer',
            'Software Developer',
            'Computer Programmer',
            'Backend Developer',
            'Software Tester',
            'QA Engineer'
        }:
            continue

        matches = [
            s for s in remaining
            if normalize(s) in set(map(normalize, alternatives))
        ]

        if len(matches) > 1:
            groups.append(matches)

            remaining = [
                s for s in remaining
                if s not in matches
            ]

    return groups + [[s] for s in remaining], optional


SPECIALTY = {
    line.split('|')[0]: tuple(line.split('|')[1].split(','))
    for line in """Software Engineer|Data Structures,Software Testing,System Design
Software Developer|Data Structures,Git
Computer Programmer|Data Structures
Full Stack Developer|JavaScript,React,Node.js
Frontend Developer|HTML,CSS,JavaScript,React
Backend Developer|SQL,REST API
Web Developer|HTML,CSS,JavaScript,React
Mobile App Developer|Android Development,Kotlin
AI Engineer|Machine Learning,Deep Learning,Natural Language Processing
Machine Learning Engineer|Machine Learning,Scikit-learn,TensorFlow
Data Scientist|Statistics,Machine Learning,Data Analysis
Data Analyst|Data Analysis,Data Visualization,Power BI,Tableau,Excel
Cyber Security Analyst|Network Security,Security Monitoring,Incident Response,Cryptography,Risk Assessment
Network Engineer|Networking
Cloud Engineer|Cloud Computing,AWS,Azure
DevOps Engineer|Docker,CI/CD
Database Administrator|SQL,Database Management
UI/UX Designer|Figma,UI Design,UX Research
Software Tester|Software Testing
QA Engineer|Software Testing,Selenium
Systems Analyst|Data Analysis,Database Management,System Administration,Software Testing
IT Support Engineer|Troubleshooting,Operating Systems,System Administration
Network Support Specialist|Networking
System Administrator|System Administration
Cloud Support Engineer|AWS,Azure
Business Intelligence Analyst|Power BI,Tableau,Data Visualization
Statistician|Statistics
Operations Research Analyst|Mathematics,Statistics,Data Analysis
Data Engineer|SQL,ETL,Database Management
Data Warehouse Specialist|Data Warehousing
Data Visualization Specialist|Data Visualization,Power BI,Tableau,Matplotlib
Reporting Analyst|Excel,Power BI,Data Analysis
AI Research Specialist|Machine Learning,Deep Learning
Predictive Analytics Specialist|Statistics,Machine Learning
Deep Learning Engineer|Deep Learning,TensorFlow,PyTorch,Keras
Computer Vision Engineer|Computer Vision,OpenCV
NLP Engineer|Natural Language Processing
Robotics Engineer|ROS,Robot Programming,Control Systems,Sensors
MLOps Engineer|Machine Learning
AI Application Developer|Machine Learning
Information Security Analyst|Risk Assessment,Security Monitoring,Access Control,Network Security
Ethical Hacker|Network Security,Wireshark,Security Auditing
Security Engineer|Network Security,Cloud Security,Cryptography,Access Control
Digital Forensics Analyst|Digital Forensics
SOC Analyst|Security Monitoring,Incident Response
Incident Response Analyst|Incident Response
Cloud Security Engineer|Cloud Security
Security Auditor|Security Auditing,Risk Assessment
Network Security Engineer|Network Security,Firewalls
Security Risk Analyst|Risk Assessment
Mechanical Engineer|Machine Design,Thermodynamics,Fluid Mechanics,ANSYS
Industrial Engineer|Manufacturing,Quality Control,Industrial Automation
Manufacturing Engineer|Manufacturing,CNC Programming,CAD/CAM
Mechanical Drafter|Engineering Drawing,AutoCAD,SolidWorks,CATIA,Creo
Mechanical Technician|Maintenance,Manufacturing,CNC Programming
Mechatronics Engineer|Control Systems,Sensors,PLC,Embedded Systems
Design Engineer|Machine Design,SolidWorks,CATIA,Creo
CAD Designer|AutoCAD,SolidWorks,CATIA
CNC Technician|CNC Programming
Quality Engineer|Quality Control
Maintenance Engineer|Maintenance
Production Engineer|Manufacturing
Thermal Engineer|Thermodynamics,Fluid Mechanics
Automotive Engineer|Vehicle Design,Engine Technology,Transmission Systems,Electric Vehicles
Materials Engineer|Material Science
Civil Engineer|Structural Analysis,Soil Mechanics,Concrete Technology,Construction Management,STAAD.Pro,ETABS
Transportation Engineer|Transportation Engineering
Water Resources Engineer|Hydrology
Surveyor|Surveying
Civil CAD Drafter|AutoCAD,Revit,SketchUp,Building Design
Civil Engineering Technician|Surveying,Concrete Technology,Quantity Surveying,Estimation and Costing
Surveying Technician|Surveying
Structural Engineer|Structural Analysis,STAAD.Pro,ETABS
Site Engineer|Construction Management,Surveying,Concrete Technology
Quantity Surveyor|Quantity Surveying,Estimation and Costing
Estimation Engineer|Estimation and Costing
BIM Modeler|Revit,Building Design
Geotechnical Engineer|Soil Mechanics
Construction Planning Engineer|Project Planning,Construction Management
GIS Technician|GIS
Electrical Engineer|Power Systems,Electrical Machines,Power Electronics,Circuit Design
Electrical Technician|Electrical Testing,Electrical Maintenance,Instrumentation
Electrical Drafter|AutoCAD Electrical,Electrical Drawing
Energy Engineer|Renewable Energy,Power Systems
Wind Energy Engineer|Wind Energy
Solar Energy Engineer|Solar Energy
Power Systems Engineer|Power Systems,ETAP
Electrical Design Engineer|Circuit Design,AutoCAD Electrical,Electrical Drawing
Control Systems Engineer|Control Systems,PLC
PLC Automation Engineer|PLC,SCADA
Electrical Maintenance Engineer|Electrical Maintenance
Instrumentation Technician|Instrumentation
Power Electronics Engineer|Power Electronics
Electrical Testing Technician|Electrical Testing
Electronics Engineer|Circuit Design,PCB Design,Digital Electronics,Signal Processing,Embedded C
Embedded Systems Engineer|Microcontrollers,Embedded C,Embedded Systems
Electronics Technician|Circuit Design,Electrical Testing,Proteus,Multisim
Computer Hardware Engineer|Digital Electronics,PCB Design,Circuit Design,Microcontrollers
Telecommunication Engineer|Communication Systems,Signal Processing
Signal Processing Engineer|Signal Processing
PCB Design Engineer|PCB Design
IoT Developer|IoT
Firmware Developer|Embedded C,Microcontrollers
VLSI Design Engineer|VLSI,Verilog
Electronics Testing Technician|Electrical Testing,Proteus,Multisim
Communication Systems Engineer|Communication Systems
Hardware Design Engineer|PCB Design,Circuit Design
Automation Technician|PLC,SCADA,Industrial Automation
Automotive Technician|Vehicle Diagnostics,Vehicle Maintenance,Engine Technology
Fuel Cell Engineer|Fuel Cells
Vehicle Design Engineer|Vehicle Design
EV Engineer|Electric Vehicles
Vehicle Diagnostics Technician|Vehicle Diagnostics
Automotive Maintenance Technician|Vehicle Maintenance
Powertrain Engineer|Engine Technology,Transmission Systems
Automotive CAD Designer|AutoCAD,SolidWorks,CATIA,Creo
Chemical Engineer|Process Simulation,Process Control,Process Design,Chemical Analysis,Heat Transfer,Mass Transfer
Environmental Engineer|Environmental Management
Environmental Technician|Environmental Management,Laboratory Testing
Process Engineer|Process Simulation,Process Design,Process Control
Process Design Engineer|Process Design,Heat Transfer,Mass Transfer
Process Control Engineer|Process Control
Chemical Plant Engineer|Process Control,Industrial Safety
Chemical Quality Specialist|Chemical Analysis,Quality Control
Environmental Testing Technician|Laboratory Testing,Environmental Management
Water Treatment Engineer|Water Treatment
Materials Testing Specialist|Material Science,Laboratory Testing
Chemical Production Engineer|Process Design,Process Control
Robotics Technician|Robot Programming,ROS
Robot Programmer|Robot Programming,ROS
PLC Engineer|PLC,SCADA
Industrial Automation Engineer|Industrial Automation,PLC,SCADA
Robotic Design Engineer|ROS,Control Systems,Sensors""".splitlines()
}


COMPOUND_GATES = {
    'Full Stack Developer': [
        ('HTML', 'CSS', 'JavaScript', 'React'),
        ('SQL', 'Node.js')
    ],

    'MLOps Engineer': [
        ('Machine Learning',),
        ('Docker', 'Cloud Computing')
    ],

    'AI Application Developer': [
        ('Machine Learning',),
        ('REST API', 'SQL')
    ]
}


def recommend_careers(
    branch,
    selected_skills,
    top_n=5,
    career_goal='',
    interest='',
    favorite_subject='',
    technical_skill_level='',
    experience=''
):

    if branch not in get_branches():
        raise ValueError('Invalid engineering branch')

    data = get_branch_data(branch)

    if career_goal and career_goal not in data['careers']:
        raise ValueError('Invalid career goal')

    if (
        (interest and interest not in data['interests'])
        or
        (favorite_subject and favorite_subject not in data['subjects'])
    ):
        raise ValueError('Invalid subject or interest')

    if isinstance(selected_skills, str):
        selected_skills = selected_skills.split(',')

    selected = {
        normalize(s): s.strip()
        for s in (selected_skills or [])
        if isinstance(s, str) and s.strip()
    }

    if not selected or top_n <= 0:
        return []

    results = []

    for _, row in careers[
        careers['Engineering Branch'] == branch
    ].iterrows():

        code = row['O*NET-SOC Code']
        title = row['Career']

        groups, optional = profile_groups(
            code, title, branch
        )

        profile = get_career_skills(
            code, title, branch
        )

        if not groups:
            continue

        required_map = {
            normalize(s): s
            for s in profile
        }

        matched = [
            s for k, s in required_map.items()
            if k in selected
        ]

        covered = [
            g for g in groups
            if any(normalize(s) in selected for s in g)
        ]

        if len(matched) < 2 or len(covered) < 2:
            continue

        specialty = set(
            map(normalize, SPECIALTY.get(title, []))
        )

        if not specialty & set(selected) & set(required_map):
            continue

        if any(
            not set(map(normalize, domain))
            & set(selected)
            & set(required_map)
            for domain in COMPOUND_GATES.get(title, [])
        ):
            continue

        missing = [
            ' or '.join(g)
            for g in groups
            if g not in covered
        ]

        satisfied = [
            s for g in covered
            for s in g
            if normalize(s) not in selected
        ]

        unmatched = [
            s for k, s in selected.items()
            if k not in required_map
        ]

        readiness = 100 * len(covered) / len(groups)

        if readiness < 20:
            continue

        match = 100 * len(matched) / len(selected)

        optional_matched = [
            s for s in optional
            if normalize(s) in selected
        ]

        total_units = len(groups) + len(optional)

        profile_coverage = (
            100 * (len(covered) + len(optional_matched))
            / total_units
        )

        evidence = readiness

        goal_fit = 100 if title == career_goal else 0

        interest_fit = (
            topic_fit(interest, title, profile)
            if interest else 0
        )

        subject_fit = (
            topic_fit(favorite_subject, title, profile)
            if favorite_subject else 0
        )

        preference_bonus = (
            0.60 * goal_fit
            + 0.20 * interest_fit
            + 0.20 * subject_fit
        )

        relevance_weight = 0.45 - 0.30 * (readiness / 100)
        readiness_weight = 0.85 - relevance_weight

        order_score = (
            readiness_weight * readiness
            + relevance_weight * match
            + 0.10 * preference_bonus
            + 0.05 * profile_coverage
        )

        results.append({
            'Career': title,
            'Career Code': code,
            'Description': row['Description'],
            'Official Title': row.get('Official Title', title),
            'Match Score': round(match, 2),
            'Skill Readiness': round(readiness, 2),
            'Profile Coverage': round(profile_coverage, 2),
            'Ranking Score': round(evidence, 2),
            'Preference Score': round(evidence, 2),
            'Order Score': round(order_score, 2),
            'Matched Skills': matched,
            'Missing Skills': missing,
            'Unmatched Skills': unmatched,
            'Alternative Skills': satisfied,
            'Optional Skills': optional,
            'Covered Groups': len(covered),
            'Total Groups': len(groups),
            'Interest Fit': interest_fit,
            'Subject Fit': subject_fit,
            'Goal Fit': goal_fit
        })

    ml_scores = (
        get_ml_scores(branch, list(selected.values()))
        if results else {}
    )

    results.sort(
        key=lambda r: (
            r['Order Score'],
            r['Career'] == career_goal,
            len(r['Matched Skills']),
            ml_scores.get(r['Career'], 0)
        ),
        reverse=True
    )

    return results[:top_n]

def analyze_career_goal(branch, career_goal, selected_skills):

    if not career_goal:
        return None

    rows = careers[
        (careers["Engineering Branch"] == branch)
        & (careers["Career"] == career_goal)
    ]

    if rows.empty:
        raise ValueError("Invalid career goal")

    row = rows.iloc[0]
    code = row["O*NET-SOC Code"]

    if isinstance(selected_skills, str):
        selected_skills = selected_skills.split(",")

    selected = {
        normalize(s)
        for s in (selected_skills or [])
        if isinstance(s, str) and s.strip()
    }

    profile = get_career_skills(
        code, career_goal, branch
    )

    groups, optional = profile_groups(
        code, career_goal, branch
    )

    covered = [
        group for group in groups
        if any(normalize(s) in selected for s in group)
    ]

    matched = [
        skill for skill in profile
        if normalize(skill) in selected
    ]

    missing = [
        " or ".join(group)
        for group in groups
        if group not in covered
    ]

    optional_known = [
        skill for skill in optional
        if normalize(skill) in selected
    ]

    optional_missing = [
        skill for skill in optional
        if normalize(skill) not in selected
    ]

    alternatives = [
        skill
        for group in covered
        for skill in group
        if normalize(skill) not in selected
    ]

    readiness = (
        round(100 * len(covered) / len(groups), 2)
        if groups else 0
    )

    profile_keys = set(map(normalize, profile))

    specialty_met = bool(
        set(map(normalize, SPECIALTY.get(career_goal, [])))
        & selected
        & profile_keys
    )

    compound_met = all(
        set(map(normalize, domain))
        & selected
        & profile_keys
        for domain in COMPOUND_GATES.get(career_goal, [])
    )

    eligible = (
        len(matched) >= 2
        and len(covered) >= 2
        and readiness >= 20
        and specialty_met
        and compound_met
    )

    return {
        "career": career_goal,
        "readiness": readiness,
        "matched": matched,
        "missing": missing,
        "optional_known": optional_known,
        "optional_missing": optional_missing,
        "alternatives": alternatives,
        "covered_groups": len(covered),
        "total_groups": len(groups),
        "specialty_met": specialty_met,
        "compound_met": compound_met,
        "eligible": eligible
    }