CAREER_PROFILES = {

    "15-1211.00": "SQL, Python, Database Management, System Administration, Data Analysis, Software Testing",

    "15-1212.00": "Network Security, Linux, Cryptography, Risk Assessment, Security Monitoring, Incident Response",

    "15-1221.00": "Python, Mathematics, Machine Learning, Deep Learning, Statistics, Natural Language Processing",

    "15-1231.00": "Networking, Linux, Troubleshooting, Network Security, System Administration",

    "15-1232.00": "Troubleshooting, Linux, Networking, Operating Systems, System Administration",

    "15-1241.00": "Networking, Network Security, Cloud Computing, Firewalls, AWS, Azure",

    "15-1241.01": "Communication Systems, Networking, Signal Processing, Digital Electronics",

    "15-1242.00": "SQL, Database Management, Python, Linux, System Administration",

    "15-1243.01": "SQL, Python, Database Management, Data Analysis, Data Visualization",

    "15-1244.00": "Linux, Networking, System Administration, Cloud Computing, Docker, Troubleshooting",

    "15-1251.00": "C, C++, Python, Java, Data Structures, Git, SQL",

    "15-1252.00": "Java, Python, C++, Git, Data Structures, SQL, Software Testing, Docker",

    "15-1253.00": "Software Testing, Java, Python, SQL, Git, Troubleshooting",

    "15-1254.00": "HTML, CSS, JavaScript, React, SQL, Git",

    "15-1255.00": "HTML, CSS, JavaScript, React",

    "15-1299.04": "Linux, Python, Networking, Network Security, Wireshark, Security Auditing",

    "15-1299.05": "Network Security, Cryptography, Cloud Security, Access Control, Firewalls",

    "15-1299.06": "Digital Forensics, Linux, Python, Incident Response, Security Monitoring",

    "15-2031.00": "Python, Mathematics, Statistics, Excel, Data Analysis, Machine Learning",

    "15-2041.00": "Statistics, R, Python, Mathematics, Excel, Data Visualization",

    "15-2051.00": "Python, R, SQL, NumPy, Pandas, Matplotlib, Scikit-learn, Machine Learning, Statistics, TensorFlow, PyTorch, Keras, Deep Learning, OpenCV, Computer Vision, Natural Language Processing",

    "15-2051.01": "SQL, Power BI, Tableau, Excel, Data Analysis, Data Visualization",

    "17-1022.00": "Surveying, AutoCAD, GIS, Engineering Drawing",

    "17-2041.00": "Aspen HYSYS, Aspen Plus, Process Simulation, Process Control, Chemical Analysis, Heat Transfer, Mass Transfer, Fluid Mechanics, Thermodynamics, Process Design",

    "17-2051.00": "AutoCAD, STAAD.Pro, ETABS, Structural Analysis, Soil Mechanics, Concrete Technology, Construction Management, Estimation and Costing",

    "17-2051.01": "AutoCAD, GIS, Surveying, Project Planning, Construction Management",

    "17-2051.02": "Fluid Mechanics, AutoCAD, Environmental Management, Project Planning",

    "17-2061.00": "Digital Electronics, PCB Design, Circuit Design, Microcontrollers, Embedded C, VLSI, Verilog",

    "17-2071.00": "MATLAB, Simulink, ETAP, Power Systems, Electrical Machines, Power Electronics, Circuit Design, Control Systems",

    "17-2072.00": "Proteus, Multisim, PCB Design, Circuit Design, Embedded C, Digital Electronics, Signal Processing",

    "17-2072.01": "Arduino, Raspberry Pi, IoT, Microcontrollers, Communication Systems",

    "17-2081.00": "Environmental Management, Chemical Analysis, Industrial Safety, Laboratory Testing",

    "17-2112.00": "Manufacturing, Quality Control, CAD/CAM, Maintenance, Industrial Automation",

    "17-2112.02": "Quality Control, Laboratory Testing, Process Control, Industrial Safety",

    "17-2112.03": "Manufacturing, CNC Programming, CAD/CAM, Quality Control, Industrial Automation, PLC, SCADA",

    "17-2131.00": "Material Science, Chemical Analysis, Laboratory Testing, Quality Control",

    "17-2141.00": "AutoCAD, SolidWorks, CATIA, ANSYS, Creo, Machine Design, Thermodynamics, Fluid Mechanics, Material Science",

    "17-2141.01": "Thermodynamics, Fluid Mechanics, Electric Vehicles, MATLAB, ANSYS",

    "17-2141.02": "CATIA, SolidWorks, ANSYS, Vehicle Design, Engine Technology, Transmission Systems, Electric Vehicles",

    "17-2199.03": "Renewable Energy, Power Systems, Electrical Machines, MATLAB",

    "17-2199.05": "Arduino, Raspberry Pi, PLC, SCADA, Sensors, Control Systems, Embedded Systems, MATLAB",

    "17-2199.07": "Signal Processing, MATLAB, Circuit Design, Digital Electronics",

    "17-2199.08": "Python, C++, ROS, Arduino, Raspberry Pi, Sensors, Robot Programming, Computer Vision, Control Systems, SolidWorks",

    "17-2199.10": "Renewable Energy, Electrical Machines, Power Systems, MATLAB",

    "17-2199.11": "Renewable Energy, Power Electronics, Electrical Testing, Circuit Design",

    "17-3011.00": "AutoCAD, Revit, SketchUp, Engineering Drawing, Building Design",

    "17-3012.00": "AutoCAD Electrical, Electrical Drawing, Circuit Design, PCB Design",

    "17-3013.00": "AutoCAD, SolidWorks, CATIA, Creo, Engineering Drawing, CAD/CAM",

    "17-3022.00": "Surveying, AutoCAD, Concrete Technology, Quantity Surveying, Estimation and Costing, Project Planning",

    "17-3023.00": "Electrical Testing, Electrical Maintenance, Instrumentation, Circuit Design, Proteus, Multisim",

    "17-3024.00": "PLC, SCADA, Sensors, Embedded Systems, Industrial Automation, Control Systems",

    "17-3024.01": "Robot Programming, ROS, Arduino, Sensors, PLC, Industrial Automation",

    "17-3025.00": "Environmental Management, Laboratory Testing, Chemical Analysis, Industrial Safety",

    "17-3027.00": "Maintenance, Manufacturing, CNC Programming, Quality Control, Engineering Drawing",

    "17-3027.01": "Vehicle Diagnostics, Vehicle Maintenance, Automotive Electronics, Engine Technology, Transmission Systems",

    "17-3031.00": "Surveying, GIS, AutoCAD, Engineering Drawing"

}

ADDITIONAL_SKILLS = {

    "15-1211.00": [
        "Networking",
        "Cloud Computing"
    ],

    "15-1212.00": [
        "SQL",
        "Operating Systems"
    ],

    "17-2071.00": [
        "PLC",
        "SCADA"
    ],

    "17-2072.00": [
        "Simulink"
    ],

    "17-2041.00": [
        "MATLAB"
    ]

}

for code, extra_skills in ADDITIONAL_SKILLS.items():

    existing = CAREER_PROFILES[code].split(", ")

    combined = list(dict.fromkeys(
        existing + extra_skills
    ))

    CAREER_PROFILES[code] = ", ".join(combined)