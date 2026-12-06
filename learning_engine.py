"""CareerTwinAI learning recommendations. Durations are planning estimates."""

LEARNING_RESOURCES = {'access control': ('Microsoft Learn', 'https://learn.microsoft.com/training/'),
 'android development': ('Android Developers', 'https://developer.android.com/courses'),
 'ansys': ('Ansys Innovation Courses', 'https://innovationspace.ansys.com/'),
 'arduino': ('Arduino', 'https://docs.arduino.cc/'),
 'aspen hysys': ('AspenTech', 'https://www.aspentech.com/'),
 'aspen plus': ('AspenTech', 'https://www.aspentech.com/'),
 'autocad': ('Autodesk', 'https://www.autodesk.com/learn'),
 'autocad electrical': ('Autodesk', 'https://www.autodesk.com/learn'),
 'automotive electronics': ('NPTEL', 'https://nptel.ac.in/courses'),
 'aws': ('AWS Skill Builder', 'https://skillbuilder.aws/'),
 'azure': ('Microsoft Learn', 'https://learn.microsoft.com/training/azure/'),
 'building design': ('Autodesk', 'https://www.autodesk.com/learn'),
 'c': ('Microsoft Learn', 'https://learn.microsoft.com/en-us/cpp/c-language/'),
 'c++': ('Microsoft Learn', 'https://learn.microsoft.com/en-us/cpp/cpp/'),
 'cad/cam': ('Autodesk', 'https://www.autodesk.com/learn'),
 'catia': ('Dassault Systemes', 'https://www.3ds.com/'),
 'chemical analysis': ('NPTEL', 'https://nptel.ac.in/courses'),
 'ci/cd': ('GitHub Actions', 'https://docs.github.com/en/actions'),
 'circuit design': ('KiCad', 'https://docs.kicad.org/'),
 'cloud computing': ('Microsoft Learn', 'https://learn.microsoft.com/training/azure/'),
 'cloud security': ('Microsoft Learn', 'https://learn.microsoft.com/training/'),
 'cnc programming': ('Autodesk', 'https://www.autodesk.com/learn'),
 'communication systems': ('NPTEL', 'https://nptel.ac.in/courses'),
 'computer vision': ('OpenCV', 'https://docs.opencv.org/'),
 'concrete technology': ('NPTEL', 'https://nptel.ac.in/courses'),
 'construction management': ('NPTEL', 'https://nptel.ac.in/courses'),
 'control systems': ('MathWorks', 'https://matlabacademy.mathworks.com/'),
 'creo': ('PTC', 'https://www.ptc.com/en/education'),
 'cryptography': ('NPTEL', 'https://nptel.ac.in/courses'),
 'css': ('MDN', 'https://developer.mozilla.org/en-US/docs/Web/CSS'),
 'data analysis': ('Pandas', 'https://pandas.pydata.org/docs/'),
 'data structures': ('OpenDSA', 'https://opendsa-server.cs.vt.edu/'),
 'data visualization': ('Matplotlib', 'https://matplotlib.org/stable/'),
 'data warehousing': ('Microsoft Learn', 'https://learn.microsoft.com/training/'),
 'database management': ('PostgreSQL', 'https://www.postgresql.org/docs/'),
 'deep learning': ('TensorFlow', 'https://www.tensorflow.org/tutorials'),
 'digital electronics': ('NPTEL', 'https://nptel.ac.in/courses'),
 'digital forensics': ('NIST', 'https://www.nist.gov/'),
 'docker': ('Docker', 'https://docs.docker.com/learn/'),
 'electric vehicles': ('NPTEL', 'https://nptel.ac.in/courses'),
 'electrical drawing': ('Autodesk', 'https://www.autodesk.com/learn'),
 'electrical machines': ('NPTEL', 'https://nptel.ac.in/courses'),
 'electrical maintenance': ('NPTEL', 'https://nptel.ac.in/courses'),
 'electrical testing': ('NPTEL', 'https://nptel.ac.in/courses'),
 'embedded c': ('Microchip', 'https://developerhelp.microchip.com/'),
 'embedded systems': ('Arduino', 'https://docs.arduino.cc/'),
 'engine technology': ('NPTEL', 'https://nptel.ac.in/courses'),
 'engineering drawing': ('NPTEL', 'https://nptel.ac.in/courses'),
 'environmental management': ('NPTEL', 'https://nptel.ac.in/courses'),
 'estimation and costing': ('NPTEL', 'https://nptel.ac.in/courses'),
 'etabs': ('Computers and Structures', 'https://www.csiamerica.com/'),
 'etap': ('ETAP', 'https://etap.com/'),
 'etl': ('Microsoft Learn', 'https://learn.microsoft.com/training/'),
 'excel': ('Microsoft Support', 'https://support.microsoft.com/excel'),
 'figma': ('Figma', 'https://help.figma.com/'),
 'firewalls': ('Cisco Networking Academy', 'https://www.netacad.com/'),
 'fluid mechanics': ('NPTEL', 'https://nptel.ac.in/courses'),
 'fuel cells': ('NPTEL', 'https://nptel.ac.in/courses'),
 'gis': ('QGIS', 'https://www.qgis.org/resources/hub/'),
 'git': ('Git', 'https://git-scm.com/doc'),
 'heat transfer': ('NPTEL', 'https://nptel.ac.in/courses'),
 'html': ('MDN', 'https://developer.mozilla.org/en-US/docs/Web/HTML'),
 'hydrology': ('NPTEL', 'https://nptel.ac.in/courses'),
 'incident response': ('NIST', 'https://www.nist.gov/cyberframework'),
 'industrial automation': ('Siemens', 'https://www.siemens.com/'),
 'industrial safety': ('NPTEL', 'https://nptel.ac.in/courses'),
 'information security': ('NIST', 'https://www.nist.gov/cyberframework'),
 'instrumentation': ('NPTEL', 'https://nptel.ac.in/courses'),
 'iot': ('Arduino', 'https://docs.arduino.cc/'),
 'java': ('Oracle', 'https://dev.java/learn/'),
 'javascript': ('MDN', 'https://developer.mozilla.org/en-US/docs/Web/JavaScript'),
 'keras': ('Keras', 'https://keras.io/getting_started/'),
 'kotlin': ('Kotlin', 'https://kotlinlang.org/docs/home.html'),
 'laboratory testing': ('NPTEL', 'https://nptel.ac.in/courses'),
 'linux': ('Ubuntu', 'https://ubuntu.com/tutorials'),
 'machine design': ('NPTEL', 'https://nptel.ac.in/courses'),
 'machine learning': ('Google', 'https://developers.google.com/machine-learning/crash-course'),
 'maintenance': ('NPTEL', 'https://nptel.ac.in/courses'),
 'manufacturing': ('NPTEL', 'https://nptel.ac.in/courses'),
 'mass transfer': ('NPTEL', 'https://nptel.ac.in/courses'),
 'material science': ('NPTEL', 'https://nptel.ac.in/courses'),
 'mathematics': ('Khan Academy', 'https://www.khanacademy.org/math'),
 'matlab': ('MathWorks', 'https://matlabacademy.mathworks.com/'),
 'matplotlib': ('Matplotlib', 'https://matplotlib.org/stable/tutorials/'),
 'microcontrollers': ('Arduino', 'https://docs.arduino.cc/'),
 'multisim': ('NI', 'https://www.ni.com/'),
 'natural language processing': ('Hugging Face', 'https://huggingface.co/learn'),
 'network security': ('Cisco Networking Academy', 'https://www.netacad.com/'),
 'networking': ('Cisco Networking Academy', 'https://www.netacad.com/'),
 'node.js': ('Node.js', 'https://nodejs.org/learn'),
 'numpy': ('NumPy', 'https://numpy.org/learn/'),
 'opencv': ('OpenCV', 'https://docs.opencv.org/'),
 'operating systems': ('NPTEL', 'https://nptel.ac.in/courses'),
 'pandas': ('Pandas', 'https://pandas.pydata.org/docs/getting_started/'),
 'pcb design': ('KiCad', 'https://docs.kicad.org/'),
 'plc': ('Siemens', 'https://www.siemens.com/'),
 'power bi': ('Microsoft Learn', 'https://learn.microsoft.com/training/powerplatform/power-bi/'),
 'power electronics': ('NPTEL', 'https://nptel.ac.in/courses'),
 'power systems': ('NPTEL', 'https://nptel.ac.in/courses'),
 'process control': ('MathWorks', 'https://matlabacademy.mathworks.com/'),
 'process design': ('NPTEL', 'https://nptel.ac.in/courses'),
 'process simulation': ('DWSIM', 'https://dwsim.org/'),
 'project planning': ('NPTEL', 'https://nptel.ac.in/courses'),
 'proteus': ('Labcenter Electronics', 'https://www.labcenter.com/'),
 'python': ('Python', 'https://docs.python.org/3/tutorial/'),
 'pytorch': ('PyTorch', 'https://docs.pytorch.org/tutorials/'),
 'quality control': ('NPTEL', 'https://nptel.ac.in/courses'),
 'quantity surveying': ('NPTEL', 'https://nptel.ac.in/courses'),
 'r': ('R Project', 'https://www.r-project.org/'),
 'raspberry pi': ('Raspberry Pi', 'https://www.raspberrypi.com/documentation/'),
 'react': ('React', 'https://react.dev/learn'),
 'renewable energy': ('NREL', 'https://www.nrel.gov/'),
 'rest api': ('Microsoft Learn', 'https://learn.microsoft.com/azure/architecture/best-practices/api-design'),
 'revit': ('Autodesk', 'https://www.autodesk.com/learn'),
 'risk assessment': ('NIST', 'https://www.nist.gov/cyberframework'),
 'robot programming': ('ROS', 'https://docs.ros.org/'),
 'ros': ('ROS', 'https://docs.ros.org/'),
 'scada': ('Siemens', 'https://www.siemens.com/'),
 'scikit-learn': ('Scikit-learn', 'https://scikit-learn.org/stable/getting_started.html'),
 'security auditing': ('NIST', 'https://www.nist.gov/cyberframework'),
 'security monitoring': ('Microsoft Learn', 'https://learn.microsoft.com/training/'),
 'selenium': ('Selenium', 'https://www.selenium.dev/documentation/'),
 'sensors': ('Arduino', 'https://docs.arduino.cc/'),
 'signal processing': ('MathWorks', 'https://matlabacademy.mathworks.com/'),
 'simulink': ('MathWorks', 'https://matlabacademy.mathworks.com/'),
 'sketchup': ('SketchUp', 'https://learn.sketchup.com/'),
 'software testing': ('ISTQB', 'https://www.istqb.org/'),
 'soil mechanics': ('NPTEL', 'https://nptel.ac.in/courses'),
 'solar energy': ('NPTEL', 'https://nptel.ac.in/courses'),
 'solidworks': ('MySolidWorks', 'https://my.solidworks.com/'),
 'sql': ('PostgreSQL', 'https://www.postgresql.org/docs/current/tutorial.html'),
 'staad.pro': ('Bentley Systems', 'https://www.bentley.com/'),
 'statistics': ('OpenStax', 'https://openstax.org/'),
 'structural analysis': ('NPTEL', 'https://nptel.ac.in/courses'),
 'surveying': ('NPTEL', 'https://nptel.ac.in/courses'),
 'system administration': ('Red Hat', 'https://www.redhat.com/en/services/training'),
 'system design': ('Microsoft Learn', 'https://learn.microsoft.com/azure/architecture/'),
 'tableau': ('Tableau', 'https://www.tableau.com/learn/training'),
 'tensorflow': ('TensorFlow', 'https://www.tensorflow.org/tutorials'),
 'thermodynamics': ('NPTEL', 'https://nptel.ac.in/courses'),
 'transmission systems': ('NPTEL', 'https://nptel.ac.in/courses'),
 'transportation engineering': ('NPTEL', 'https://nptel.ac.in/courses'),
 'troubleshooting': ('Cisco Networking Academy', 'https://www.netacad.com/'),
 'ui design': ('Figma', 'https://help.figma.com/'),
 'ux research': ('NPTEL', 'https://nptel.ac.in/courses'),
 'vehicle design': ('Autodesk', 'https://www.autodesk.com/learn'),
 'vehicle diagnostics': ('NPTEL', 'https://nptel.ac.in/courses'),
 'vehicle maintenance': ('NPTEL', 'https://nptel.ac.in/courses'),
 'verilog': ('HDLBits', 'https://hdlbits.01xz.net/wiki/Main_Page'),
 'vlsi': ('NPTEL', 'https://nptel.ac.in/courses'),
 'water treatment': ('NPTEL', 'https://nptel.ac.in/courses'),
 'wind energy': ('NPTEL', 'https://nptel.ac.in/courses'),
 'wireshark': ('Wireshark', 'https://www.wireshark.org/docs/')}

CAREER_PROJECTS = {'AI Application Developer': 'AI-Based Student FAQ Application',
 'AI Engineer': 'Intelligent FAQ Classification System',
 'AI Research Specialist': 'ML Algorithm Comparison Study',
 'Automation Technician': 'Virtual Conveyor Automation Simulation',
 'Automotive CAD Designer': 'Vehicle Body CAD Model',
 'Automotive Engineer': 'Vehicle Performance Data Analysis',
 'Automotive Maintenance Technician': 'Vehicle Maintenance Scheduling System',
 'Automotive Technician': 'Vehicle Service Record Dashboard',
 'BIM Modeler': 'Conceptual BIM Building Model',
 'Backend Developer': 'Academic Records REST API',
 'Business Intelligence Analyst': 'Business Performance Dashboard',
 'CAD Designer': 'Parametric Component Design',
 'CNC Technician': 'Virtual CNC Machining Simulation',
 'Chemical Engineer': 'Virtual Chemical Process Analysis',
 'Chemical Plant Engineer': 'Virtual Chemical Plant Layout Model',
 'Chemical Production Engineer': 'Chemical Production Data Analysis',
 'Chemical Quality Specialist': 'Chemical Quality Control Dashboard',
 'Civil CAD Drafter': 'Residential Building CAD Drawing',
 'Civil Engineer': 'Conceptual Building Planning Model',
 'Civil Engineering Technician': 'Construction Material Estimation Tool',
 'Cloud Engineer': 'Cloud Architecture Design Prototype',
 'Cloud Security Engineer': 'Cloud Security Configuration Review Model',
 'Cloud Support Engineer': 'Cloud Service Monitoring Dashboard',
 'Communication Systems Engineer': 'Digital Communication Simulation',
 'Computer Hardware Engineer': 'Virtual Computer Hardware Architecture Model',
 'Computer Programmer': 'Library Search Application',
 'Computer Vision Engineer': 'Image Classification Prototype',
 'Construction Planning Engineer': 'Construction Project Scheduling Tool',
 'Control Systems Engineer': 'Virtual Feedback Control Simulation',
 'Cyber Security Analyst': 'Security Awareness Dashboard',
 'Data Analyst': 'Student Performance Analytics Dashboard',
 'Data Engineer': 'Sample Data Processing Pipeline',
 'Data Scientist': 'Public Dataset Predictive Analysis',
 'Data Visualization Specialist': 'Interactive Public Data Dashboard',
 'Data Warehouse Specialist': 'Academic Data Warehouse Prototype',
 'Database Administrator': 'Academic Database Prototype',
 'Deep Learning Engineer': 'Neural Network Classification Demo',
 'Design Engineer': 'Parametric Product Design Model',
 'DevOps Engineer': 'Local Software Testing Pipeline',
 'Digital Forensics Analyst': 'Synthetic Evidence Documentation Demo',
 'EV Engineer': 'Electric Vehicle Energy Consumption Analysis',
 'Electrical Design Engineer': 'Virtual Electrical System Layout',
 'Electrical Drafter': 'Electrical Schematic Drawing Portfolio',
 'Electrical Engineer': 'Electrical Energy Consumption Analysis',
 'Electrical Maintenance Engineer': 'Electrical Maintenance Planning Dashboard',
 'Electrical Technician': 'Virtual Electrical Circuit Analysis',
 'Electrical Testing Technician': 'Simulated Electrical Testing Report System',
 'Electronics Engineer': 'Digital Electronics Simulation',
 'Electronics Technician': 'Virtual Electronic Circuit Evaluation',
 'Electronics Testing Technician': 'Electronic Component Test Data Dashboard',
 'Embedded Systems Engineer': 'Virtual Embedded Monitoring System',
 'Energy Engineer': 'Energy Efficiency Analysis Dashboard',
 'Environmental Engineer': 'Environmental Data Analysis Dashboard',
 'Environmental Technician': 'Environmental Monitoring Data Dashboard',
 'Environmental Testing Technician': 'Sample Environmental Quality Analysis',
 'Estimation Engineer': 'Building Cost Estimation Tool',
 'Ethical Hacker': 'Cybersecurity Awareness and Defensive Audit Simulator',
 'Firmware Developer': 'Virtual Microcontroller Monitoring Application',
 'Frontend Developer': 'Responsive Portfolio Website',
 'Fuel Cell Engineer': 'Fuel Cell Performance Data Simulation',
 'Full Stack Developer': 'Student Portfolio Web Application',
 'GIS Technician': 'Geographic Data Mapping Application',
 'Geotechnical Engineer': 'Sample Soil Data Analysis',
 'Hardware Design Engineer': 'Virtual Digital Hardware Design Model',
 'IT Support Engineer': 'IT Helpdesk Ticket Tracker',
 'Incident Response Analyst': 'Mock Incident Reporting Dashboard',
 'Industrial Automation Engineer': 'Virtual Production Line Simulation',
 'Industrial Engineer': 'Production Workflow Simulation',
 'Information Security Analyst': 'Information Security Risk Assessment Dashboard',
 'Instrumentation Technician': 'Virtual Sensor Calibration Analysis',
 'IoT Developer': 'Simulated Environmental Monitoring Dashboard',
 'MLOps Engineer': 'Local Machine Learning Model Monitoring Pipeline',
 'Machine Learning Engineer': 'Student Performance Classification',
 'Maintenance Engineer': 'Preventive Maintenance Scheduler',
 'Manufacturing Engineer': 'Manufacturing Process Planning Model',
 'Materials Engineer': 'Engineering Material Selection Tool',
 'Materials Testing Specialist': 'Material Strength Test Data Analysis',
 'Mechanical Drafter': 'Mechanical Component Drawing Portfolio',
 'Mechanical Engineer': 'Mechanical Assembly CAD Model',
 'Mechanical Technician': 'Mechanical Equipment Inspection Dashboard',
 'Mechatronics Engineer': 'Virtual Sensor and Control System',
 'Mobile App Developer': 'Student Study Planner App',
 'NLP Engineer': 'Text Classification Application',
 'Network Engineer': 'Virtual Network Topology Model',
 'Network Security Engineer': 'Virtual Network Security Architecture Model',
 'Network Support Specialist': 'Network Issue Tracking Dashboard',
 'Operations Research Analyst': 'Resource Allocation Optimization Model',
 'PCB Design Engineer': 'Educational PCB Layout Model',
 'PLC Automation Engineer': 'Virtual PLC Process Control Simulation',
 'PLC Engineer': 'Virtual Automation Sequence Model',
 'Power Electronics Engineer': 'Low-Voltage Circuit Simulation',
 'Power Systems Engineer': 'Virtual Power Distribution Model',
 'Powertrain Engineer': 'Powertrain Performance Data Analysis',
 'Predictive Analytics Specialist': 'Student Performance Prediction Dashboard',
 'Process Control Engineer': 'Virtual Process Control Simulation',
 'Process Design Engineer': 'Conceptual Process Flow Model',
 'Process Engineer': 'Virtual Process Efficiency Analysis',
 'Production Engineer': 'Production Efficiency Monitoring Dashboard',
 'QA Engineer': 'Software Quality Evaluation Dashboard',
 'Quality Engineer': 'Quality Inspection Analytics Dashboard',
 'Quantity Surveyor': 'Construction Quantity Estimator',
 'Reporting Analyst': 'Automated Academic Reporting System',
 'Robot Programmer': 'Simulated Robot Movement Program',
 'Robotic Design Engineer': 'Virtual Robotic Arm CAD Model',
 'Robotics Engineer': 'Virtual Robot Navigation Simulation',
 'Robotics Technician': 'Virtual Robot Maintenance Dashboard',
 'SOC Analyst': 'Synthetic Security Event Monitoring Dashboard',
 'Security Auditor': 'Security Compliance Checklist Tool',
 'Security Engineer': 'Defensive Security Architecture Prototype',
 'Security Risk Analyst': 'Information Security Risk Scoring Tool',
 'Signal Processing Engineer': 'Sample Signal Analysis Tool',
 'Site Engineer': 'Construction Site Progress Tracking System',
 'Software Developer': 'Personal Expense Tracker',
 'Software Engineer': 'Student Task Tracker',
 'Software Tester': 'Application Test Case Portfolio',
 'Solar Energy Engineer': 'Solar Energy Estimation Tool',
 'Statistician': 'Statistical Survey Analysis',
 'Structural Engineer': 'Simulated Building Frame Analysis',
 'Surveying Technician': 'Sample Land Survey Mapping Tool',
 'Surveyor': 'Sample Survey Data Mapping',
 'System Administrator': 'Local System Resource Monitoring Dashboard',
 'Systems Analyst': 'College System Requirements Model',
 'Telecommunication Engineer': 'Virtual Communication Network Simulation',
 'Thermal Engineer': 'Virtual Heat Transfer Analysis',
 'Transportation Engineer': 'Traffic Flow Data Analysis',
 'UI/UX Designer': 'Student Portal Interface Prototype',
 'VLSI Design Engineer': 'Digital Logic Simulation',
 'Vehicle Design Engineer': 'Conceptual Vehicle CAD Model',
 'Vehicle Diagnostics Technician': 'Sample Diagnostic Data Dashboard',
 'Water Resources Engineer': 'Water Resource Management Data Analysis',
 'Water Treatment Engineer': 'Water Quality Data Analysis',
 'Web Developer': 'College Event Registration Website',
 'Wind Energy Engineer': 'Wind Energy Performance Analysis'}

BRANCH_PROJECTS = {'Artificial Intelligence & Data Science': ('Data Analysis and Visualization',
                                            'Analyze a public dataset and create visualizations to '
                                            'communicate meaningful insights.'),
 'Artificial Intelligence & Machine Learning': ('Machine Learning Classification System',
                                                'Train and evaluate a classification model using a suitable '
                                                'public dataset.'),
 'Automobile Engineering': ('Vehicle Performance Analysis',
                            'Analyze sample vehicle performance data and prepare a comparative report.'),
 'Chemical Engineering': ('Chemical Process Simulation',
                          'Create a virtual process model and study its theoretical operating parameters.'),
 'Civil Engineering': ('Residential Building Planning Model',
                       'Prepare a conceptual building layout, material estimation and project '
                       'documentation.'),
 'Computer Science & Engineering': ('Software Application Prototype',
                                    'Develop a software application with data storage, version control and '
                                    'functional testing.'),
 'Cyber Security Engineering': ('Security Awareness Dashboard',
                                'Create an educational dashboard explaining security risks, preventive '
                                'measures and safe computing practices.'),
 'Electrical Engineering': ('Electrical Energy Analysis Simulation',
                            'Create a software-based simulation to study energy consumption and efficiency.'),
 'Electronics & Telecommunication': ('Digital Circuit Simulation',
                                     'Design and simulate a basic digital circuit using suitable simulation '
                                     'software.'),
 'Information Technology': ('IT Service Management Prototype',
                            'Develop a system for recording IT service requests, tracking issues and '
                            'generating reports.'),
 'Mechanical Engineering': ('Mechanical Component Design',
                            'Create a CAD model of a mechanical component and document its design '
                            'specifications.'),
 'Robotics & Automation Engineering': ('Virtual Robot Simulation',
                                       'Develop a simulated robot model and demonstrate basic automated '
                                       'movement.')}

RESOURCE_PORTALS = {'Ansys Innovation Courses',
 'AspenTech',
 'Bentley Systems',
 'Cisco Networking Academy',
 'Computers and Structures',
 'DWSIM',
 'Dassault Systemes',
 'ETAP',
 'Figma',
 'ISTQB',
 'Labcenter Electronics',
 'MySolidWorks',
 'NI',
 'NIST',
 'NREL',
 'OpenStax',
 'PTC',
 'R Project',
 'Red Hat',
 'Siemens'}

# Interest projects are separate exploratory activities, not new career predictions.
INTEREST_PROJECTS = {
    'Software Development': 'Study Planner Application',
    'Web Development': 'Responsive College Information Website',
    'Artificial Intelligence': 'Educational FAQ Classifier',
    'Data Science': 'Public Dataset Exploration Notebook',
    'Database Management': 'Academic Records Database',
    'Software Testing': 'Sample Application Test Suite',
    'Cyber Security': 'Security Awareness Quiz',
    'Networking': 'Virtual Campus Network Diagram',
    'IT Support': 'Helpdesk Ticket Tracker',
    'Cloud Computing': 'Conceptual Cloud Service Architecture',
    'System Administration': 'Local Resource Usage Dashboard',
    'Data Analysis': 'Public Survey Data Dashboard',
    'Business Intelligence': 'Sample Sales Reporting Dashboard',
    'Machine Learning': 'Public Dataset Classification Study',
    'Data Visualization': 'Interactive Public Data Charts',
    'Research': 'Published Study Comparison Report',
    'Deep Learning': 'Image Classification Evaluation Notebook',
    'Computer Vision': 'Public Image Dataset Classifier',
    'AI Research': 'Model Evaluation Comparison Study',
    'Robotics': 'Virtual Robot Navigation Model',
    'Natural Language Processing': 'Text Category Classifier',
    'Network Security': 'Defensive Network Policy Diagram',
    'Digital Forensics': 'Synthetic Evidence Inventory',
    'Security Analysis': 'Mock Security Risk Dashboard',
    'Cloud Security': 'Conceptual Cloud Access Policy Review',
    'Information Security': 'Information Protection Checklist',
    'Incident Response': 'Mock Incident Documentation Exercise',
    'Machine Design': 'Conceptual Mechanical Assembly CAD Model',
    'Manufacturing': 'Sample Production Workflow Analysis',
    'Automobile Technology': 'Vehicle Performance Dataset Study',
    'Maintenance': 'Preventive Maintenance Schedule',
    'Product Design': 'Conceptual Product CAD Portfolio',
    'Industrial Automation': 'Virtual Production Sequence Simulation',
    'Building Design': 'Conceptual Building Layout',
    'Construction': 'Sample Construction Schedule',
    'Structural Design': 'Virtual Frame Comparison Model',
    'Surveying': 'Sample Survey Map',
    'Transportation': 'Public Traffic Data Dashboard',
    'Infrastructure Development': 'Conceptual Infrastructure Planning Report',
    'Power Generation': 'Sample Generation Data Comparison',
    'Electrical Design': 'Virtual Electrical Layout Diagram',
    'Renewable Energy': 'Renewable Energy Dataset Comparison',
    'Electrical Maintenance': 'Sample Maintenance Record Dashboard',
    'Power Distribution': 'Virtual Distribution Network Diagram',
    'Embedded Systems': 'Virtual Sensor Display Prototype',
    'Telecommunication': 'Digital Communication Simulation',
    'Electronics Design': 'Virtual Digital Logic Model',
    'IoT': 'Simulated Sensor Data Dashboard',
    'Signal Processing': 'Sample Signal Visualization',
    'Hardware Development': 'Virtual Hardware Block Diagram',
    'Vehicle Design': 'Conceptual Vehicle CAD Model',
    'Electric Vehicles': 'EV Energy Dataset Comparison',
    'Automobile Manufacturing': 'Vehicle Production Workflow Study',
    'Vehicle Maintenance': 'Sample Vehicle Service Planner',
    'Automotive Research': 'Published Vehicle Performance Comparison',
    'Engine Technology': 'Published Engine Efficiency Data Study',
    'Chemical Processing': 'Virtual Process Flow Comparison',
    'Process Design': 'Conceptual Process Flow Diagram',
    'Quality Control': 'Sample Quality Inspection Dashboard',
    'Environmental Engineering': 'Public Water Quality Data Dashboard',
    'Mechatronics': 'Virtual Sensor and Actuator Model',
    'Smart Manufacturing': 'Simulated Production Monitoring Dashboard',
}


def get_learning_level(report):
    level = report.get('technical_skill_level', 'Beginner')
    experience = report.get('experience', 'Fresher')
    if level == 'Beginner':
        return 'Foundation'
    if level == 'Average' or experience == 'Fresher':
        return 'Foundation to Intermediate'
    if level == 'Excellent' and experience == 'Intermediate':
        return 'Advanced'
    return 'Intermediate'


def get_learning_resource(skill):
    provider, link = LEARNING_RESOURCES.get(skill.strip().lower(), ('NPTEL', 'https://nptel.ac.in/courses'))
    if provider == 'NPTEL':
        kind = 'Course Catalogue - Search by Topic'
    elif provider in RESOURCE_PORTALS or link.rstrip('/') == 'https://learn.microsoft.com/training':
        kind = 'Provider Portal - Search by Topic'
    else:
        kind = 'Learning Resource or Documentation'
    return dict(provider=provider, link=link, link_type=kind)


def learning_items(report):
    known = {s.strip().casefold() for s in report.get('strengths', [])}
    seen = set()
    items = []
    for field, priority in [('missing', 'Recommended'), ('optional', 'Optional')]:
        for group in report.get(field, []):
            options = list(dict.fromkeys(s.strip() for s in group.split(' or ') if s.strip()))
            if not options or any(s.casefold() in known for s in options):
                continue
            key = frozenset(s.casefold() for s in options)
            if key in seen:
                continue
            seen.add(key)
            items.append((options, priority))
    return items


def get_learning_skills(report):
    return [' or '.join(options) for options, _ in learning_items(report)]


def generate_courses(report):
    result = []
    for options, priority in learning_items(report):
        for i, skill in enumerate(options):
            result.append(dict(title=skill, description=f'Learn {skill} for {report["career"]}. ' + ('Choose one skill from this alternative group.' if len(options)>1 else 'Complete a practice exercise.'), level='Foundation to Intermediate' if priority == 'Recommended' else get_learning_level(report), duration='Self-paced', cost='Check provider', search_topic=skill, alternatives=[s for s in options if s != skill], priority=priority if i == 0 else 'Alternative', **get_learning_resource(skill)))
    return result


def project_details(title):
    t = title.lower()
    if 'study planner' in t or 'task tracker' in t:
        return ('Build a small application to add, edit and complete tasks, store sample records and test input validation.', 'Working application, sample records and test cases')
    if any(x in t for x in ('security', 'audit', 'incident', 'evidence')):
        return ('Use fictional records to document defensive controls, risks and preventive recommendations; no live targets.', 'Mock assessment and defensive recommendations')
    if any(x in t for x in ('cad', 'drawing', 'layout', 'schematic', 'architecture', 'diagram')):
        return ('Create a conceptual digital model with labeled components and design assumptions; compare two design options.', 'Digital model, annotated drawings and comparison report')
    if any(x in t for x in ('classification', 'prediction', 'predictive', 'classifier', 'neural network', 'algorithm')):
        return ('Use a public or synthetic dataset; compare a baseline with a model and document evaluation results.', 'Notebook, evaluation metrics and limitations report')
    if any(x in t for x in ('simulation', 'virtual', 'simulated', 'conceptual')):
        return ('Use software simulation only; compare two virtual scenarios and record assumptions and results. No physical equipment or live systems.', 'Simulation screenshots and comparison report')
    if any(x in t for x in ('dashboard', 'analysis', 'analytics', 'reporting', 'survey', 'data', 'study')):
        return ('Use public or synthetic records; organize data, compare results and present three findings with charts or tables.', 'Dataset summary, visualizations and findings report')
    if any(x in t for x in ('security', 'audit', 'incident', 'evidence')):
        return ('Use fictional records to document defensive controls, risks and preventive recommendations; no live targets.', 'Mock assessment and defensive recommendations')
    return ('Create an educational prototype with sample inputs, a clear output and documented test cases; demonstrate its main workflow.', 'Prototype, sample outputs and test report')


def generate_projects(report):
    career = report['career']
    branch = report['branch']
    level = get_learning_level(report)
    difficulty = {'Foundation':'Beginner','Foundation to Intermediate':'Beginner','Intermediate':'Intermediate','Advanced':'Advanced'}[level]
    duration = {'Beginner':'1-2 Weeks','Intermediate':'2-4 Weeks','Advanced':'4-6 Weeks'}[difficulty]
    scope = {'Beginner':'Keep the scope small and follow a guided example.', 'Intermediate':'Compare alternatives and document independent testing.', 'Advanced':'Evaluate limitations and compare multiple approaches.'}[difficulty]
    fallback = BRANCH_PROJECTS.get(branch, ('Engineering Practice Project',''))[0]
    primary = CAREER_PROJECTS.get(career, fallback)
    interest = report.get('interest', '')
    goal = report.get('goal', '')
    secondary = INTEREST_PROJECTS.get(interest, fallback)
    if secondary == primary:
        secondary += ' - Comparative Study'
    third = CAREER_PROJECTS.get(goal) if goal not in ('', 'Not decided', career) else None
    third = third if third and third not in (primary, secondary) else primary + ' - Portfolio Extension'
    skills = [opts[0] for opts, priority in learning_items(report) if priority == 'Recommended']
    skills = skills or list(report.get('strengths', []))
    result = []
    for title, purpose, target in [(primary, 'Recommended career project', skills[:3]), (secondary, 'Interest exploration: '+interest if interest else 'Branch exploration', []), (third, 'Career goal exploration: '+goal if third == CAREER_PROJECTS.get(goal) else 'Portfolio extension', skills[:4] if third.endswith('Portfolio Extension') else [])]:
        description, deliverable = project_details(title)
        project_difficulty, project_duration = difficulty, duration
        project_scope = scope
        if purpose == 'Portfolio extension':
            project_difficulty = 'Intermediate' if difficulty == 'Beginner' else 'Advanced'
            project_duration = '3-6 Weeks'
            description += ' Extend the primary work with two additional features or comparison scenarios, repeat testing and document improvements.'
            deliverable = 'Extended ' + deliverable.lower() + ', comparison and portfolio report'
            project_scope = 'Build on the completed primary project.'
        if interest == 'Software Development' and purpose.startswith('Interest exploration'):
            target = ['Programming', 'Software Testing']
        result.append(dict(title=title, difficulty=project_difficulty, duration=project_duration, description=purpose+'. '+description+' '+project_scope, skills=target, deliverable=deliverable))
    return result


def generate_roadmap(report):
    result = []
    for options, priority in learning_items(report):
        result.append(dict(stage='Core Skill Development' if priority=='Recommended' else 'Optional Skill Development', title='Learn '+options[0], duration='1-3 Weeks', description=f'Study {options[0]} fundamentals, complete a small exercise and document your results. '+('Choose one alternative, not all.' if len(options)>1 else ''), alternatives=options[1:], priority=priority))
    subject = report.get('favorite_subject')
    if subject:
        result.append(dict(stage='Subject Application',title='Apply '+subject,duration='1-2 Weeks',description=f'Prepare a worked example or conceptual model connecting {subject} to {report["career"]}.'))
    for p in generate_projects(report)[:2]:
        result.append(dict(stage='Practical Application',title=p['title'],duration=p['duration'],description=p['description']))
    goal = report.get('goal','')
    result.extend([dict(stage='Portfolio Development',title='Build Career Portfolio',duration='1-2 Weeks',description='Document your project outputs, tests and learning progress.'),dict(stage='Career Preparation',title='Prepare for Career Opportunities',duration='2-3 Weeks',description=f'Prepare a resume and practice interview topics for {report["career"]}.'+ (f' Compare the requirements of your separate goal, {goal}.' if goal not in ('','Not decided',report['career']) else ''))])
    return result



def preferred_learning_report(report):

    goal = report.get("goal_analysis")

    if not goal or goal["career"] == report["career"]:
        return None

    return dict(
        report,
        career=goal["career"],
        strengths=goal["matched"],
        missing=goal["missing"],
        optional=goal["optional_missing"],
        alternatives=goal["alternatives"],
        goal=goal["career"],
        goal_analysis=None
    )


_original_generate_courses = generate_courses
_original_generate_roadmap = generate_roadmap
_original_generate_projects = generate_projects


def generate_courses(report):

    result = _original_generate_courses(report)

    preferred = preferred_learning_report(report)

    if not preferred:
        return result

    existing = {
        item["title"].strip().casefold(): item
        for item in result
    }

    for item in _original_generate_courses(preferred):

        key = item["title"].strip().casefold()

        if key in existing:
            existing[key]["description"] += (
                " Also relevant to your preferred career: "
                + preferred["career"] + "."
            )
            continue

        item["description"] = (
            "Preferred career: " + preferred["career"]
            + ". " + item["description"]
        )

        result.append(item)
        existing[key] = item

    return result


def generate_roadmap(report):

    result = _original_generate_roadmap(report)

    preferred = preferred_learning_report(report)

    if not preferred:
        return organize_roadmap(result)

    existing = {
        item["title"].strip().casefold(): item
        for item in result
    }

    for options, priority in learning_items(preferred):

        title = "Learn " + options[0]
        key = title.strip().casefold()

        if key in existing:
            existing[key]["description"] += (
                " Also relevant to " + preferred["career"] + "."
            )
            continue

        item = dict(
            stage="Preferred Career Development",
            title=title,
            duration="1-3 Weeks",
            description=(
                "Develop this skill for "
                + preferred["career"]
                + " through guided learning and practice."
                + (
                    " Choose one alternative."
                    if len(options) > 1 else ""
                )
            ),
            alternatives=options[1:],
            priority=priority
        )

        result.append(item)
        existing[key] = item

    project = CAREER_PROJECTS.get(preferred["career"])

    if project:
        description, deliverable = project_details(project)

        result.append(dict(
            stage="Preferred Career Project",
            title=project,
            duration="2-4 Weeks",
            description=description + " Deliverable: " + deliverable
        ))

    return organize_roadmap(result)


def generate_projects(report):

    result = _original_generate_projects(report)

    preferred = preferred_learning_report(report)

    if not preferred:
        return result

    target = CAREER_PROJECTS.get(preferred["career"])

    skills = [
        options[0]
        for options, priority in learning_items(preferred)
        if priority == "Recommended"
    ]

    if not skills:
        skills = preferred["strengths"]

    for project in result:
        if project["title"] == target:
            project["skills"] = skills[:4]

    return result



def organize_roadmap(items):

    def stage_order(item):

        stage = item.get("stage", "").casefold()
        title = item.get("title", "").casefold()

        if "portfolio" in stage:
            return 80

        if "career preparation" in stage:
            return 90

        if "optional" in stage:
            return 30

        if "preferred career development" in stage:
            if item.get("priority", "").casefold() == "optional":
                return 30
            return 20

        if "preferred career project" in stage:
            return 70

        if title.startswith("learn "):
            return 10

        if "subject" in stage:
            return 40

        if "practical" in stage or "project" in stage:
            return 50

        return 60

    ordered = sorted(items, key=stage_order)

    result = []
    seen = set()

    for item in ordered:

        key = item["title"].strip().casefold()

        if key not in seen:
            result.append(item)
            seen.add(key)

    return result



INTEREST_PROJECT_SKILLS = {
    "Software Development": ["Programming", "Software Testing", "Data Structures"],
    "Web Development": ["HTML", "CSS", "JavaScript"],
    "Artificial Intelligence": ["Python", "Machine Learning", "Natural Language Processing"],
    "Data Science": ["Python", "Statistics", "Data Analysis"],
    "Database Management": ["SQL", "Database Design", "Database Management"],
    "Software Testing": ["Software Testing", "Test Case Design", "Documentation"],
    "Cyber Security": ["Cyber Security", "Security Awareness", "Risk Assessment"],
    "Networking": ["Networking", "Network Topology", "Network Design"],
    "IT Support": ["IT Support", "Troubleshooting", "Ticket Management"],
    "Cloud Computing": ["Cloud Computing", "Cloud Architecture", "System Design"],
    "System Administration": ["Linux", "System Administration", "System Monitoring"],
    "Data Analysis": ["Data Analysis", "Statistics", "Data Visualization"],
    "Business Intelligence": ["Data Analysis", "Business Intelligence", "Data Visualization"],
    "Machine Learning": ["Python", "Machine Learning", "Model Evaluation"],
    "Data Visualization": ["Data Analysis", "Data Visualization", "Statistics"],
    "Research": ["Research Methods", "Literature Review", "Technical Documentation"],
    "Deep Learning": ["Python", "Deep Learning", "Model Evaluation"],
    "Computer Vision": ["Python", "Computer Vision", "Image Classification"],
    "AI Research": ["Machine Learning", "Statistics", "Model Evaluation"],
    "Robotics": ["Robotics", "Simulation", "Control Systems"],
    "Natural Language Processing": ["Python", "Natural Language Processing", "Text Classification"],
    "Network Security": ["Networking", "Network Security", "Security Policy"],
    "Digital Forensics": ["Digital Forensics", "Evidence Documentation", "Report Writing"],
    "Security Analysis": ["Risk Assessment", "Security Analysis", "Data Visualization"],
    "Cloud Security": ["Cloud Computing", "Cloud Security", "Access Control"],
    "Information Security": ["Information Security", "Risk Assessment", "Security Policy"],
    "Incident Response": ["Incident Response", "Incident Documentation", "Risk Assessment"],
    "Machine Design": ["CAD", "Machine Design", "Engineering Drawing"],
    "Manufacturing": ["Manufacturing Processes", "Production Planning", "Process Analysis"],
    "Automobile Technology": ["Automobile Engineering", "Vehicle Performance Analysis", "Data Analysis"],
    "Maintenance": ["Maintenance Planning", "Preventive Maintenance", "Technical Documentation"],
    "Product Design": ["CAD", "Product Design", "Engineering Drawing"],
    "Industrial Automation": ["PLC", "Industrial Automation", "Simulation"],
    "Building Design": ["AutoCAD", "Building Planning", "Engineering Drawing"],
    "Construction": ["Construction Planning", "Project Scheduling", "Documentation"],
    "Structural Design": ["Structural Analysis", "Structural Design", "Simulation"],
    "Surveying": ["Surveying", "GIS", "Mapping"],
    "Transportation": ["Transportation Engineering", "Traffic Analysis", "Data Visualization"],
    "Infrastructure Development": ["Infrastructure Planning", "Project Planning", "Technical Documentation"],
    "Power Generation": ["Power Systems", "Energy Analysis", "Data Analysis"],
    "Electrical Design": ["Electrical Design", "Circuit Analysis", "Engineering Drawing"],
    "Renewable Energy": ["Renewable Energy", "Energy Analysis", "Data Visualization"],
    "Electrical Maintenance": ["Electrical Maintenance", "Maintenance Planning", "Documentation"],
    "Power Distribution": ["Power Systems", "Power Distribution", "Electrical Drawing"],
    "Embedded Systems": ["Embedded Systems", "Microcontrollers", "Simulation"],
    "Telecommunication": ["Communication Systems", "Digital Communication", "Simulation"],
    "Electronics Design": ["Digital Electronics", "Circuit Design", "Simulation"],
    "IoT": ["Internet of Things", "Sensor Data Analysis", "Data Visualization"],
    "Signal Processing": ["Signal Processing", "MATLAB", "Data Visualization"],
    "Hardware Development": ["Digital Electronics", "Hardware Design", "Engineering Drawing"],
    "Vehicle Design": ["CAD", "Vehicle Design", "Engineering Drawing"],
    "Electric Vehicles": ["Electric Vehicles", "Energy Analysis", "Data Analysis"],
    "Automobile Manufacturing": ["Manufacturing Processes", "Production Planning", "Process Analysis"],
    "Vehicle Maintenance": ["Vehicle Maintenance", "Maintenance Planning", "Documentation"],
    "Automotive Research": ["Automotive Engineering", "Research Methods", "Data Analysis"],
    "Engine Technology": ["Thermodynamics", "Engine Performance Analysis", "Data Analysis"],
    "Chemical Processing": ["Chemical Engineering", "Process Simulation", "Process Analysis"],
    "Process Design": ["Process Design", "Process Flow Diagrams", "Technical Documentation"],
    "Quality Control": ["Quality Control", "Statistical Analysis", "Data Visualization"],
    "Environmental Engineering": ["Environmental Engineering", "Water Quality Analysis", "Data Visualization"],
    "Mechatronics": ["Mechatronics", "Control Systems", "Simulation"],
    "Smart Manufacturing": ["Industrial Automation", "Production Monitoring", "Data Analysis"]
}


BRANCH_PROJECT_SKILLS = {
    "Computer Science & Engineering": ["Programming", "Database Management", "Software Testing", "Git"],
    "Information Technology": ["IT Support", "Database Management", "Reporting"],
    "Artificial Intelligence & Data Science": ["Python", "Data Analysis", "Data Visualization"],
    "Artificial Intelligence & Machine Learning": ["Python", "Machine Learning", "Model Evaluation"],
    "Cyber Security Engineering": ["Cyber Security", "Risk Assessment", "Security Awareness"],
    "Mechanical Engineering": ["CAD", "Machine Design", "Engineering Drawing"],
    "Civil Engineering": ["AutoCAD", "Building Planning", "Material Estimation"],
    "Electrical Engineering": ["Electrical Engineering", "Energy Analysis", "Simulation"],
    "Electronics & Telecommunication": ["Digital Electronics", "Circuit Design", "Simulation"],
    "Automobile Engineering": ["Automobile Engineering", "Vehicle Performance Analysis", "Data Analysis"],
    "Chemical Engineering": ["Chemical Engineering", "Process Simulation", "Process Analysis"],
    "Robotics & Automation Engineering": ["Robotics", "Control Systems", "Simulation"]
}


def project_profile_skills(report):

    required = [
        options[0]
        for options, priority in learning_items(report)
        if priority == "Recommended"
    ]

    return list(dict.fromkeys(
        required + list(report.get("strengths", []))
    ))[:4]


_previous_generate_projects = generate_projects


def generate_projects(report):

    projects = _previous_generate_projects(report)

    branch = report["branch"]
    interest = report.get("interest", "")
    preferred = preferred_learning_report(report)

    primary_skills = project_profile_skills(report)

    interest_skills = INTEREST_PROJECT_SKILLS.get(
        interest,
        BRANCH_PROJECT_SKILLS.get(branch, [])
    )

    preferred_skills = (
        project_profile_skills(preferred)
        if preferred else []
    )

    for project in projects:

        description = project["description"]
        title = project["title"]

        if description.startswith("Interest exploration:"):
            project["skills"] = list(interest_skills)

        elif description.startswith("Branch exploration"):
            project["skills"] = list(
                BRANCH_PROJECT_SKILLS.get(branch, [])
            )

        elif description.startswith("Career goal exploration:"):
            if preferred_skills:
                project["skills"] = preferred_skills

        elif description.startswith("Recommended career project"):
            if primary_skills:
                project["skills"] = primary_skills

        elif description.startswith("Portfolio extension"):
            if primary_skills:
                project["skills"] = primary_skills

        if not project.get("skills"):
            project["skills"] = list(
                BRANCH_PROJECT_SKILLS.get(branch, [])
            )

        project["skills"] = list(dict.fromkeys(
            project["skills"]
        ))

    return projects
