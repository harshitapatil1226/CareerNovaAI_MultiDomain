# careers.py
# Multi-Domain Career Nova AI — domain + career knowledge base.
#
# Structure:
# DOMAINS = {
#     "domain_key": {
#         "label": "Display Name",
#         "interests": ["Interest option 1", "Interest option 2", ...],
#         "careers": {
#             "Career Name": {
#                 "skills": [...],
#                 "roadmap": [(phase_name, [skills...]), ...],
#                 "courses": [...],
#                 "jobs": [...],
#             }
#         }
#     }
# }

DOMAINS = {

    # ---------------------------------------------------------------
    "it": {
        "label": "Information Technology",
        "interests": ["Data", "Web Development", "Cyber Security", "Cloud Computing"],
        "careers": {
            "Data Scientist": {
                "skills": ["Python", "SQL", "Statistics", "Machine Learning", "Deep Learning", "NLP", "Data Visualization", "Power BI"],
                "roadmap": [
                    ("Foundation", ["Python", "NumPy", "Pandas"]),
                    ("Data", ["Statistics", "SQL", "Data Visualization"]),
                    ("Machine Learning", ["Machine Learning", "Model Evaluation", "Feature Engineering"]),
                    ("Advanced", ["Deep Learning", "NLP", "Generative AI"]),
                    ("Career", ["Projects", "GitHub", "Resume", "Interview Preparation"]),
                ],
                "courses": ["Python for Data Science", "SQL Fundamentals", "Statistics for Data Science", "Machine Learning Fundamentals"],
                "jobs": ["Data Analyst", "Junior Data Scientist", "ML Intern", "Business Intelligence Analyst"],
            },
            "Machine Learning Engineer": {
                "skills": ["Python", "SQL", "Machine Learning", "Deep Learning", "TensorFlow", "NLP", "Git"],
                "roadmap": [
                    ("Foundation", ["Python", "NumPy", "Pandas"]),
                    ("ML", ["Machine Learning", "Scikit-learn", "Model Evaluation"]),
                    ("Deep Learning", ["Neural Networks", "TensorFlow", "Deep Learning"]),
                    ("Advanced", ["NLP", "Generative AI", "MLOps"]),
                    ("Career", ["ML Projects", "GitHub", "Resume", "Interview Preparation"]),
                ],
                "courses": ["Python", "Machine Learning", "Deep Learning", "TensorFlow"],
                "jobs": ["ML Intern", "Junior ML Engineer", "AI Engineer"],
            },
            "Data Analyst": {
                "skills": ["SQL", "Excel", "Python", "Statistics", "Power BI", "Data Visualization"],
                "roadmap": [
                    ("Foundation", ["Excel", "SQL"]),
                    ("Analysis", ["Statistics", "Python", "Pandas"]),
                    ("Visualization", ["Power BI", "Data Visualization"]),
                    ("Projects", ["Dashboard Projects", "Portfolio", "GitHub"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["Advanced Excel", "SQL Fundamentals", "Power BI", "Python for Data Analysis"],
                "jobs": ["Data Analyst", "BI Analyst", "Reporting Analyst"],
            },
            "Web Developer": {
                "skills": ["HTML", "CSS", "JavaScript", "React", "Node.js", "SQL", "Git"],
                "roadmap": [
                    ("Foundation", ["HTML", "CSS", "JavaScript"]),
                    ("Frontend", ["React", "Responsive Design"]),
                    ("Backend", ["Node.js", "REST APIs", "SQL"]),
                    ("Projects", ["Full Stack Projects", "GitHub"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["HTML/CSS/JavaScript", "React", "Node.js", "SQL"],
                "jobs": ["Frontend Developer", "Full Stack Developer", "Web Developer Intern"],
            },
            "Cyber Security Analyst": {
                "skills": ["Networking", "Linux", "Python", "Cyber Security", "Ethical Hacking", "SQL", "Git"],
                "roadmap": [
                    ("Foundation", ["Networking", "Linux"]),
                    ("Security", ["Cyber Security", "Ethical Hacking"]),
                    ("Programming", ["Python", "SQL"]),
                    ("Projects", ["Security Labs", "CTF Practice"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["Computer Networking", "Linux Fundamentals", "Cyber Security Fundamentals", "Ethical Hacking"],
                "jobs": ["Security Analyst", "SOC Analyst", "Cyber Security Intern"],
            },
            "Cloud Engineer": {
                "skills": ["Linux", "Networking", "Python", "AWS", "Docker", "Git", "SQL"],
                "roadmap": [
                    ("Foundation", ["Linux", "Networking"]),
                    ("Cloud", ["AWS", "Cloud Fundamentals"]),
                    ("DevOps", ["Docker", "Git", "CI/CD"]),
                    ("Programming", ["Python", "SQL"]),
                    ("Career", ["Cloud Projects", "Resume", "Interview Preparation"]),
                ],
                "courses": ["Linux", "AWS Cloud Fundamentals", "Docker", "Python"],
                "jobs": ["Cloud Support Associate", "Cloud Engineer Intern", "DevOps Intern"],
            },
        },
    },

    # ---------------------------------------------------------------
    "medical": {
        "label": "Medical & Healthcare",
        "interests": ["Clinical Practice", "Diagnostics", "Surgery", "Public Health"],
        "careers": {
            "Doctor (MBBS)": {
                "skills": ["Biology", "Anatomy", "Physiology", "Patient Care", "Clinical Diagnosis", "Pharmacology", "Communication"],
                "roadmap": [
                    ("Foundation", ["Biology", "Chemistry", "NEET Preparation"]),
                    ("MBBS Core", ["Anatomy", "Physiology", "Biochemistry"]),
                    ("Clinical", ["Clinical Diagnosis", "Pharmacology", "Pathology"]),
                    ("Internship", ["Patient Care", "Hospital Rotations"]),
                    ("Career", ["MD/MS Specialization", "Licensing Exam", "Resume"]),
                ],
                "courses": ["NEET Preparation", "Human Anatomy", "Clinical Pharmacology", "Medical Ethics"],
                "jobs": ["Junior Resident Doctor", "General Physician", "Medical Officer"],
            },
            "Nurse": {
                "skills": ["Patient Care", "Anatomy", "First Aid", "Medication Administration", "Communication", "Clinical Documentation"],
                "roadmap": [
                    ("Foundation", ["Biology", "Anatomy", "First Aid"]),
                    ("Nursing Core", ["Patient Care", "Medication Administration"]),
                    ("Clinical Practice", ["Clinical Documentation", "Hospital Training"]),
                    ("Specialization", ["ICU/OT Nursing", "Community Health"]),
                    ("Career", ["Nursing Licensure", "Resume", "Interview Preparation"]),
                ],
                "courses": ["GNM/B.Sc Nursing", "First Aid & Emergency Care", "Patient Safety", "Medical Terminology"],
                "jobs": ["Staff Nurse", "ICU Nurse", "Community Health Nurse"],
            },
            "Pharmacist": {
                "skills": ["Pharmacology", "Chemistry", "Drug Interaction Knowledge", "Patient Counseling", "Inventory Management"],
                "roadmap": [
                    ("Foundation", ["Chemistry", "Biology"]),
                    ("Pharmacy Core", ["Pharmacology", "Pharmaceutics"]),
                    ("Practice", ["Drug Interaction Knowledge", "Patient Counseling"]),
                    ("Operations", ["Inventory Management", "Regulatory Compliance"]),
                    ("Career", ["Pharmacy License", "Resume", "Interview Preparation"]),
                ],
                "courses": ["D.Pharm/B.Pharm", "Clinical Pharmacology", "Pharmaceutical Regulations"],
                "jobs": ["Retail Pharmacist", "Hospital Pharmacist", "Pharma Sales Associate"],
            },
            "Medical Lab Technologist": {
                "skills": ["Biology", "Chemistry", "Lab Techniques", "Sample Analysis", "Equipment Handling", "Report Writing"],
                "roadmap": [
                    ("Foundation", ["Biology", "Chemistry"]),
                    ("Lab Core", ["Lab Techniques", "Microbiology"]),
                    ("Practice", ["Sample Analysis", "Equipment Handling"]),
                    ("Quality", ["Lab Safety", "Quality Control"]),
                    ("Career", ["Certification", "Resume", "Interview Preparation"]),
                ],
                "courses": ["DMLT/B.Sc MLT", "Clinical Biochemistry", "Microbiology Lab Techniques"],
                "jobs": ["Lab Technician", "Pathology Assistant", "Diagnostic Center Technologist"],
            },
            "Physiotherapist": {
                "skills": ["Anatomy", "Physiology", "Patient Assessment", "Rehabilitation Techniques", "Communication"],
                "roadmap": [
                    ("Foundation", ["Biology", "Anatomy"]),
                    ("Physio Core", ["Physiology", "Kinesiology"]),
                    ("Clinical", ["Patient Assessment", "Rehabilitation Techniques"]),
                    ("Specialization", ["Sports Physiotherapy", "Orthopedic Rehab"]),
                    ("Career", ["Licensing", "Resume", "Interview Preparation"]),
                ],
                "courses": ["BPT/MPT", "Rehabilitation Science", "Sports Injury Management"],
                "jobs": ["Physiotherapist Intern", "Clinic Physiotherapist", "Sports Physiotherapist"],
            },
        },
    },

    # ---------------------------------------------------------------
    "law": {
        "label": "Law",
        "interests": ["Corporate Law", "Litigation", "Judiciary", "Legal Research"],
        "careers": {
            "Corporate Lawyer": {
                "skills": ["Legal Research", "Contract Drafting", "Corporate Law", "Negotiation", "Communication", "Compliance"],
                "roadmap": [
                    ("Foundation", ["Constitutional Law", "Legal Research"]),
                    ("Core Law", ["Corporate Law", "Contract Drafting"]),
                    ("Practice", ["Negotiation", "Compliance"]),
                    ("Specialization", ["Mergers & Acquisitions", "Company Law"]),
                    ("Career", ["Bar Council Enrollment", "Resume", "Interview Preparation"]),
                ],
                "courses": ["LLB/BBA-LLB", "Corporate Law Fundamentals", "Contract Drafting", "Business Communication"],
                "jobs": ["Legal Associate", "Corporate Legal Intern", "Compliance Officer"],
            },
            "Litigation Lawyer": {
                "skills": ["Legal Research", "Case Analysis", "Court Procedure", "Public Speaking", "Drafting Pleadings"],
                "roadmap": [
                    ("Foundation", ["Constitutional Law", "Legal Research"]),
                    ("Core Law", ["Civil Procedure", "Criminal Procedure"]),
                    ("Practice", ["Case Analysis", "Drafting Pleadings"]),
                    ("Court Craft", ["Court Procedure", "Public Speaking"]),
                    ("Career", ["Bar Exam", "Internship under Advocate", "Resume"]),
                ],
                "courses": ["LLB", "Moot Court Practice", "Criminal Law", "Civil Procedure Code"],
                "jobs": ["Junior Advocate", "Legal Researcher", "Law Clerk"],
            },
            "Judicial Services Officer (Judge)": {
                "skills": ["Constitutional Law", "Legal Research", "Judicial Reasoning", "Writing Skills", "General Knowledge"],
                "roadmap": [
                    ("Foundation", ["Constitutional Law", "Legal Research"]),
                    ("Core Law", ["Civil Law", "Criminal Law"]),
                    ("Exam Prep", ["Judicial Services Exam", "Mock Judgments"]),
                    ("Skills", ["Judicial Reasoning", "Writing Skills"]),
                    ("Career", ["Judicial Services Exam", "Interview Preparation"]),
                ],
                "courses": ["LLB/LLM", "Judicial Services Coaching", "Legal Writing", "Current Affairs"],
                "jobs": ["Civil Judge (Junior Division)", "Judicial Magistrate", "Law Researcher for Judiciary"],
            },
            "Legal Researcher": {
                "skills": ["Legal Research", "Academic Writing", "Case Analysis", "Data Analysis", "Communication"],
                "roadmap": [
                    ("Foundation", ["Constitutional Law", "Legal Research"]),
                    ("Core Skills", ["Case Analysis", "Academic Writing"]),
                    ("Practice", ["Policy Analysis", "Data Analysis"]),
                    ("Specialization", ["Human Rights Law", "International Law"]),
                    ("Career", ["Publications", "Resume", "Interview Preparation"]),
                ],
                "courses": ["LLB/LLM", "Legal Writing & Research", "Public Policy Basics"],
                "jobs": ["Legal Research Associate", "Policy Analyst", "Think Tank Researcher"],
            },
            "Legal Advisor / Consultant": {
                "skills": ["Legal Research", "Compliance", "Contract Drafting", "Risk Assessment", "Communication"],
                "roadmap": [
                    ("Foundation", ["Constitutional Law", "Corporate Law"]),
                    ("Core Skills", ["Compliance", "Contract Drafting"]),
                    ("Practice", ["Risk Assessment", "Client Advisory"]),
                    ("Specialization", ["Taxation Law", "Labour Law"]),
                    ("Career", ["Bar Council Enrollment", "Resume", "Interview Preparation"]),
                ],
                "courses": ["LLB", "Corporate Compliance", "Taxation Law Basics"],
                "jobs": ["Legal Consultant", "In-house Legal Advisor", "Compliance Associate"],
            },
        },
    },

    # ---------------------------------------------------------------
    "finance": {
        "label": "Finance & Accounting",
        "interests": ["Investment", "Accounting & Audit", "Banking", "Financial Planning"],
        "careers": {
            "Financial Analyst": {
                "skills": ["Excel", "Financial Modeling", "Accounting", "Statistics", "Data Analysis", "Communication"],
                "roadmap": [
                    ("Foundation", ["Accounting Basics", "Excel"]),
                    ("Core", ["Financial Modeling", "Statistics"]),
                    ("Analysis", ["Data Analysis", "Valuation Techniques"]),
                    ("Tools", ["Power BI", "Financial Reporting"]),
                    ("Career", ["Certifications (CFA Level 1)", "Resume", "Interview Preparation"]),
                ],
                "courses": ["Financial Modeling", "Advanced Excel", "Corporate Finance Basics", "CFA Level 1 Prep"],
                "jobs": ["Junior Financial Analyst", "Equity Research Intern", "Finance Associate"],
            },
            "Chartered Accountant": {
                "skills": ["Accounting", "Auditing", "Taxation", "Financial Reporting", "Excel", "Attention to Detail"],
                "roadmap": [
                    ("Foundation", ["CA Foundation", "Accounting Basics"]),
                    ("Intermediate", ["CA Intermediate", "Taxation"]),
                    ("Practice", ["Auditing", "Financial Reporting"]),
                    ("Articleship", ["Practical Training", "GST Compliance"]),
                    ("Career", ["CA Final", "Resume", "Interview Preparation"]),
                ],
                "courses": ["CA Foundation/Intermediate/Final", "Taxation Fundamentals", "Auditing Standards"],
                "jobs": ["Article Assistant", "Audit Associate", "Tax Consultant"],
            },
            "Investment Banker": {
                "skills": ["Financial Modeling", "Valuation Techniques", "Excel", "Statistics", "Negotiation", "Communication"],
                "roadmap": [
                    ("Foundation", ["Accounting Basics", "Excel"]),
                    ("Core", ["Financial Modeling", "Valuation Techniques"]),
                    ("Markets", ["Capital Markets", "Statistics"]),
                    ("Deal Skills", ["Pitch Decks", "Negotiation"]),
                    ("Career", ["Internships", "Resume", "Interview Preparation"]),
                ],
                "courses": ["Investment Banking Fundamentals", "Financial Modeling & Valuation", "Capital Markets"],
                "jobs": ["Investment Banking Analyst", "M&A Intern", "Equity Research Analyst"],
            },
            "Financial Advisor": {
                "skills": ["Financial Planning", "Communication", "Investment Products Knowledge", "Risk Assessment", "Excel"],
                "roadmap": [
                    ("Foundation", ["Accounting Basics", "Financial Planning"]),
                    ("Core", ["Investment Products Knowledge", "Risk Assessment"]),
                    ("Practice", ["Client Management", "Insurance & Mutual Funds"]),
                    ("Certification", ["NISM/CFP Certification"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["Personal Financial Planning", "NISM Certification Prep", "Mutual Fund Basics"],
                "jobs": ["Wealth Management Associate", "Financial Planning Intern", "Relationship Manager"],
            },
            "Auditor": {
                "skills": ["Accounting", "Auditing", "Attention to Detail", "Financial Reporting", "Regulatory Compliance"],
                "roadmap": [
                    ("Foundation", ["Accounting Basics", "Excel"]),
                    ("Core", ["Auditing", "Financial Reporting"]),
                    ("Practice", ["Internal Controls", "Regulatory Compliance"]),
                    ("Specialization", ["Statutory Audit", "Internal Audit"]),
                    ("Career", ["Certifications", "Resume", "Interview Preparation"]),
                ],
                "courses": ["Auditing Standards", "Accounting Fundamentals", "Regulatory Compliance Basics"],
                "jobs": ["Audit Assistant", "Internal Auditor", "Compliance Analyst"],
            },
        },
    },

    # ---------------------------------------------------------------
    "government": {
        "label": "Government & Civil Services",
        "interests": ["Administration", "Law & Order", "Defence", "Banking & PSU"],
        "careers": {
            "Civil Services Officer (IAS/MPSC)": {
                "skills": ["General Knowledge", "Current Affairs", "Essay Writing", "Public Administration", "Analytical Reasoning", "Communication"],
                "roadmap": [
                    ("Foundation", ["General Knowledge", "Current Affairs"]),
                    ("Prelims", ["Analytical Reasoning", "General Studies"]),
                    ("Mains", ["Essay Writing", "Public Administration"]),
                    ("Interview", ["Communication", "Personality Development"]),
                    ("Career", ["UPSC/MPSC Exam", "Interview Preparation"]),
                ],
                "courses": ["UPSC/MPSC Foundation Course", "Essay & Answer Writing", "Indian Polity & Economy"],
                "jobs": ["Deputy Collector", "Tehsildar", "Administrative Trainee"],
            },
            "Bank PO (Probationary Officer)": {
                "skills": ["Quantitative Aptitude", "Reasoning", "English Language", "General Awareness", "Banking Knowledge"],
                "roadmap": [
                    ("Foundation", ["Quantitative Aptitude", "Reasoning"]),
                    ("Core", ["English Language", "General Awareness"]),
                    ("Banking", ["Banking Knowledge", "Computer Awareness"]),
                    ("Practice", ["Mock Tests", "Previous Papers"]),
                    ("Career", ["IBPS/SBI PO Exam", "Interview Preparation"]),
                ],
                "courses": ["Bank PO Exam Preparation", "Quantitative Aptitude", "Banking Awareness"],
                "jobs": ["Probationary Officer", "Bank Clerk", "Management Trainee"],
            },
            "Police Officer": {
                "skills": ["Physical Fitness", "General Knowledge", "Law & Order Awareness", "Discipline", "Communication"],
                "roadmap": [
                    ("Foundation", ["Physical Fitness", "General Knowledge"]),
                    ("Exam Prep", ["Reasoning", "Current Affairs"]),
                    ("Physical Training", ["Endurance Training", "Drill Practice"]),
                    ("Skills", ["Law & Order Awareness", "Discipline"]),
                    ("Career", ["Police Recruitment Exam", "Physical Test", "Interview"]),
                ],
                "courses": ["Police Bharti Preparation", "Physical Fitness Training", "General Knowledge & Reasoning"],
                "jobs": ["Police Constable", "Sub Inspector", "Home Guard"],
            },
            "Defence Officer (Army/Navy/Air Force)": {
                "skills": ["Physical Fitness", "Leadership", "General Knowledge", "Discipline", "Technical Aptitude"],
                "roadmap": [
                    ("Foundation", ["Physical Fitness", "General Knowledge"]),
                    ("Exam Prep", ["NDA/CDS Preparation", "Reasoning"]),
                    ("Physical Training", ["Endurance Training", "SSB Preparation"]),
                    ("Leadership", ["Leadership", "Team Skills"]),
                    ("Career", ["NDA/CDS Exam", "SSB Interview", "Medical Test"]),
                ],
                "courses": ["NDA/CDS Coaching", "Physical Training Program", "SSB Interview Preparation"],
                "jobs": ["Lieutenant (Army)", "Officer Trainee", "Air Force Cadet"],
            },
            "Government Clerk / Assistant": {
                "skills": ["General Knowledge", "Computer Awareness", "Typing Speed", "Reasoning", "Basic Accounting"],
                "roadmap": [
                    ("Foundation", ["General Knowledge", "Computer Awareness"]),
                    ("Core", ["Reasoning", "Basic Accounting"]),
                    ("Practice", ["Typing Speed", "Mock Tests"]),
                    ("Skills", ["MS Office", "File Management"]),
                    ("Career", ["State Government Exam", "Interview Preparation"]),
                ],
                "courses": ["Government Exam Foundation", "Typing & MS Office", "Basic Accounting"],
                "jobs": ["Clerk", "Data Entry Operator", "Administrative Assistant"],
            },
        },
    },

    # ---------------------------------------------------------------
    "design": {
        "label": "Design & Creative Arts",
        "interests": ["Visual/Graphic Design", "UI/UX Design", "Fashion Design", "Interior/Product Design"],
        "careers": {
            "Graphic Designer": {
                "skills": ["Adobe Photoshop", "Adobe Illustrator", "Typography", "Color Theory", "Creativity", "Branding"],
                "roadmap": [
                    ("Foundation", ["Design Principles", "Color Theory"]),
                    ("Tools", ["Adobe Photoshop", "Adobe Illustrator"]),
                    ("Craft", ["Typography", "Branding"]),
                    ("Portfolio", ["Design Projects", "Portfolio Building"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["Graphic Design Fundamentals", "Adobe Photoshop & Illustrator", "Typography & Branding"],
                "jobs": ["Junior Graphic Designer", "Visual Designer", "Brand Design Intern"],
            },
            "UI/UX Designer": {
                "skills": ["Figma", "Wireframing", "User Research", "Prototyping", "Design Thinking", "Communication"],
                "roadmap": [
                    ("Foundation", ["Design Thinking", "User Research"]),
                    ("Tools", ["Figma", "Wireframing"]),
                    ("Craft", ["Prototyping", "Interaction Design"]),
                    ("Portfolio", ["UX Case Studies", "Portfolio Building"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["UI/UX Design Fundamentals", "Figma Masterclass", "User Research Methods"],
                "jobs": ["Junior UI/UX Designer", "Product Design Intern", "Interaction Designer"],
            },
            "Fashion Designer": {
                "skills": ["Sketching", "Fabric Knowledge", "Pattern Making", "Creativity", "Trend Analysis", "Adobe Illustrator"],
                "roadmap": [
                    ("Foundation", ["Sketching", "Fabric Knowledge"]),
                    ("Core", ["Pattern Making", "Garment Construction"]),
                    ("Design", ["Trend Analysis", "Adobe Illustrator"]),
                    ("Portfolio", ["Collection Design", "Portfolio Building"]),
                    ("Career", ["Fashion Shows/Internship", "Resume"]),
                ],
                "courses": ["Fashion Design Fundamentals", "Pattern Making & Draping", "Fashion Illustration"],
                "jobs": ["Junior Fashion Designer", "Textile Design Intern", "Fashion Merchandiser"],
            },
            "Interior Designer": {
                "skills": ["AutoCAD", "SketchUp", "Space Planning", "Color Theory", "Creativity", "Client Communication"],
                "roadmap": [
                    ("Foundation", ["Design Principles", "Space Planning"]),
                    ("Tools", ["AutoCAD", "SketchUp"]),
                    ("Craft", ["Color Theory", "Material Knowledge"]),
                    ("Portfolio", ["Design Projects", "3D Visualization"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["Interior Design Fundamentals", "AutoCAD & SketchUp", "Space Planning & Materials"],
                "jobs": ["Junior Interior Designer", "Design Consultant Intern", "3D Visualizer"],
            },
            "Product Designer": {
                "skills": ["Sketching", "CAD Modeling", "Design Thinking", "Prototyping", "Materials Knowledge", "Creativity"],
                "roadmap": [
                    ("Foundation", ["Design Thinking", "Sketching"]),
                    ("Tools", ["CAD Modeling", "3D Printing Basics"]),
                    ("Craft", ["Prototyping", "Materials Knowledge"]),
                    ("Portfolio", ["Product Case Studies", "Portfolio Building"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["Product Design Fundamentals", "CAD for Product Design", "Design Thinking Workshop"],
                "jobs": ["Junior Product Designer", "Industrial Design Intern", "CAD Designer"],
            },
        },
    },

    # ---------------------------------------------------------------
    "education": {
        "label": "Education & Teaching",
        "interests": ["Teaching", "Academic Research", "Counseling", "Curriculum Development"],
        "careers": {
            "School Teacher": {
                "skills": ["Subject Knowledge", "Lesson Planning", "Classroom Management", "Communication", "Patience"],
                "roadmap": [
                    ("Foundation", ["Subject Knowledge", "Child Psychology Basics"]),
                    ("Pedagogy", ["Lesson Planning", "Teaching Methods"]),
                    ("Practice", ["Classroom Management", "Assessment Design"]),
                    ("Certification", ["B.Ed/D.Ed", "TET Preparation"]),
                    ("Career", ["Teaching Practice", "Resume", "Interview Preparation"]),
                ],
                "courses": ["B.Ed Foundation", "Classroom Management Techniques", "TET/CTET Preparation"],
                "jobs": ["Primary Teacher", "Subject Teacher", "Teaching Assistant"],
            },
            "College Professor / Academician": {
                "skills": ["Subject Expertise", "Research Methodology", "Academic Writing", "Public Speaking", "Mentoring"],
                "roadmap": [
                    ("Foundation", ["Subject Expertise", "Postgraduate Study"]),
                    ("Research", ["Research Methodology", "Academic Writing"]),
                    ("Qualification", ["NET/SET/Ph.D", "Publications"]),
                    ("Teaching", ["Curriculum Delivery", "Mentoring"]),
                    ("Career", ["NET/PhD Qualification", "Resume", "Interview Preparation"]),
                ],
                "courses": ["NET/SET Preparation", "Research Methodology", "Academic Writing & Publishing"],
                "jobs": ["Assistant Professor", "Research Associate", "Guest Lecturer"],
            },
            "Education Counselor": {
                "skills": ["Communication", "Counseling Skills", "Career Guidance Knowledge", "Empathy", "Data Analysis"],
                "roadmap": [
                    ("Foundation", ["Psychology Basics", "Communication"]),
                    ("Core", ["Counseling Skills", "Career Guidance Knowledge"]),
                    ("Practice", ["Student Assessment", "Empathy Building"]),
                    ("Certification", ["Career Counseling Certification"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["Career Counseling Certification", "Educational Psychology", "Communication Skills"],
                "jobs": ["School Counselor", "Career Guidance Officer", "Admissions Counselor"],
            },
            "Curriculum Designer": {
                "skills": ["Instructional Design", "Subject Knowledge", "Content Writing", "Educational Technology", "Creativity"],
                "roadmap": [
                    ("Foundation", ["Subject Knowledge", "Learning Theories"]),
                    ("Core", ["Instructional Design", "Content Writing"]),
                    ("Technology", ["Educational Technology", "E-learning Tools"]),
                    ("Practice", ["Curriculum Mapping", "Assessment Design"]),
                    ("Career", ["Portfolio", "Resume", "Interview Preparation"]),
                ],
                "courses": ["Instructional Design Fundamentals", "E-learning Content Development", "Curriculum Planning"],
                "jobs": ["Curriculum Developer", "Instructional Designer", "EdTech Content Associate"],
            },
            "Special Educator": {
                "skills": ["Special Education Techniques", "Patience", "Communication", "Behavioral Assessment", "Empathy"],
                "roadmap": [
                    ("Foundation", ["Child Psychology", "Special Education Basics"]),
                    ("Core", ["Special Education Techniques", "Behavioral Assessment"]),
                    ("Certification", ["B.Ed Special Education", "RCI Registration"]),
                    ("Practice", ["Individualized Education Plans", "Therapy Basics"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["B.Ed Special Education", "Behavioral Assessment Techniques", "Inclusive Education"],
                "jobs": ["Special Educator", "Learning Support Teacher", "Inclusive Education Facilitator"],
            },
        },
    },

    # ---------------------------------------------------------------
    "engineering": {
        "label": "Core Engineering",
        "interests": ["Mechanical", "Civil", "Electrical", "Chemical"],
        "careers": {
            "Mechanical Engineer": {
                "skills": ["AutoCAD", "SolidWorks", "Thermodynamics", "Manufacturing Processes", "Problem Solving"],
                "roadmap": [
                    ("Foundation", ["Engineering Mathematics", "Mechanics"]),
                    ("Core", ["Thermodynamics", "Manufacturing Processes"]),
                    ("Design Tools", ["AutoCAD", "SolidWorks"]),
                    ("Practice", ["Projects", "Internship"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["AutoCAD & SolidWorks", "Thermodynamics Fundamentals", "Manufacturing Technology"],
                "jobs": ["Design Engineer Trainee", "Production Engineer", "Maintenance Engineer"],
            },
            "Civil Engineer": {
                "skills": ["AutoCAD", "Structural Analysis", "Surveying", "Construction Management", "Problem Solving"],
                "roadmap": [
                    ("Foundation", ["Engineering Mathematics", "Building Materials"]),
                    ("Core", ["Structural Analysis", "Surveying"]),
                    ("Design Tools", ["AutoCAD", "STAAD Pro"]),
                    ("Practice", ["Site Training", "Construction Management"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["AutoCAD for Civil", "Structural Analysis Basics", "Construction Project Management"],
                "jobs": ["Site Engineer", "Junior Structural Engineer", "Quantity Surveyor"],
            },
            "Electrical Engineer": {
                "skills": ["Circuit Analysis", "Power Systems", "MATLAB", "PLC Programming", "Problem Solving"],
                "roadmap": [
                    ("Foundation", ["Engineering Mathematics", "Circuit Analysis"]),
                    ("Core", ["Power Systems", "Control Systems"]),
                    ("Tools", ["MATLAB", "PLC Programming"]),
                    ("Practice", ["Projects", "Internship"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["Circuit Analysis Fundamentals", "Power Systems Basics", "MATLAB & PLC Programming"],
                "jobs": ["Electrical Engineer Trainee", "Substation Engineer", "Maintenance Engineer"],
            },
            "Electronics Engineer": {
                "skills": ["Circuit Design", "Embedded Systems", "Microcontrollers", "PCB Design", "Problem Solving"],
                "roadmap": [
                    ("Foundation", ["Engineering Mathematics", "Circuit Design"]),
                    ("Core", ["Digital Electronics", "Embedded Systems"]),
                    ("Tools", ["Microcontrollers", "PCB Design"]),
                    ("Practice", ["Projects", "Internship"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["Embedded Systems Fundamentals", "Microcontroller Programming", "PCB Design Basics"],
                "jobs": ["Electronics Design Engineer", "Embedded Systems Intern", "Test Engineer"],
            },
            "Chemical Engineer": {
                "skills": ["Process Design", "Chemical Reaction Engineering", "Plant Safety", "MATLAB", "Problem Solving"],
                "roadmap": [
                    ("Foundation", ["Engineering Mathematics", "Chemistry"]),
                    ("Core", ["Chemical Reaction Engineering", "Process Design"]),
                    ("Tools", ["MATLAB", "Process Simulation Software"]),
                    ("Practice", ["Plant Training", "Plant Safety"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["Process Design Fundamentals", "Chemical Reaction Engineering", "Plant Safety & Compliance"],
                "jobs": ["Process Engineer Trainee", "Plant Engineer", "Quality Control Engineer"],
            },
        },
    },

    # ---------------------------------------------------------------
    "agriculture": {
        "label": "Agriculture & Food Science",
        "interests": ["Crop Science", "Horticulture", "Farm Management", "Food Technology"],
        "careers": {
            "Agricultural Scientist": {
                "skills": ["Soil Science", "Crop Science", "Research Methodology", "Data Analysis", "Biology"],
                "roadmap": [
                    ("Foundation", ["Biology", "Soil Science"]),
                    ("Core", ["Crop Science", "Plant Pathology"]),
                    ("Research", ["Research Methodology", "Data Analysis"]),
                    ("Practice", ["Field Trials", "Reporting"]),
                    ("Career", ["M.Sc/Ph.D Agriculture", "Resume", "Interview Preparation"]),
                ],
                "courses": ["B.Sc Agriculture", "Soil Science Fundamentals", "Crop Production Techniques"],
                "jobs": ["Agricultural Research Assistant", "Extension Officer", "Junior Scientist"],
            },
            "Agronomist": {
                "skills": ["Crop Science", "Soil Science", "Pest Management", "Field Assessment", "Communication"],
                "roadmap": [
                    ("Foundation", ["Biology", "Soil Science"]),
                    ("Core", ["Crop Science", "Pest Management"]),
                    ("Practice", ["Field Assessment", "Fertilizer Management"]),
                    ("Advisory", ["Farmer Training", "Communication"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["Agronomy Fundamentals", "Integrated Pest Management", "Soil & Fertilizer Management"],
                "jobs": ["Agronomist", "Crop Advisor", "Agri-input Sales Officer"],
            },
            "Horticulturist": {
                "skills": ["Plant Science", "Horticulture Techniques", "Soil Science", "Nursery Management", "Problem Solving"],
                "roadmap": [
                    ("Foundation", ["Biology", "Plant Science"]),
                    ("Core", ["Horticulture Techniques", "Soil Science"]),
                    ("Practice", ["Nursery Management", "Post-Harvest Handling"]),
                    ("Specialization", ["Floriculture", "Fruit & Vegetable Production"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["B.Sc Horticulture", "Nursery & Greenhouse Management", "Post-Harvest Technology"],
                "jobs": ["Horticulture Officer", "Nursery Manager", "Landscape Consultant"],
            },
            "Farm Manager": {
                "skills": ["Farm Operations", "Budgeting", "Team Management", "Crop Planning", "Problem Solving"],
                "roadmap": [
                    ("Foundation", ["Biology", "Farm Operations"]),
                    ("Core", ["Crop Planning", "Budgeting"]),
                    ("Management", ["Team Management", "Resource Planning"]),
                    ("Practice", ["Farm Internship", "Record Keeping"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["Farm Management Fundamentals", "Agri-Business Basics", "Team & Resource Management"],
                "jobs": ["Assistant Farm Manager", "Agri-Business Associate", "Field Operations Officer"],
            },
            "Food Technologist": {
                "skills": ["Food Science", "Quality Control", "Food Safety Standards", "Biology", "Chemistry"],
                "roadmap": [
                    ("Foundation", ["Biology", "Chemistry"]),
                    ("Core", ["Food Science", "Food Processing"]),
                    ("Quality", ["Quality Control", "Food Safety Standards"]),
                    ("Practice", ["Lab Training", "Product Development"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["B.Tech/B.Sc Food Technology", "Food Safety & Quality Management", "Food Processing Techniques"],
                "jobs": ["Quality Control Analyst", "Food Technologist Trainee", "Product Development Associate"],
            },
        },
    },

    # ---------------------------------------------------------------
    "psychology": {
        "label": "Psychology & Counseling",
        "interests": ["Clinical Psychology", "Counseling", "Organizational Psychology", "School Psychology"],
        "careers": {
            "Clinical Psychologist": {
                "skills": ["Psychological Assessment", "Counseling Skills", "Empathy", "Research Methodology", "Communication"],
                "roadmap": [
                    ("Foundation", ["Psychology Basics", "Human Behavior"]),
                    ("Core", ["Psychological Assessment", "Abnormal Psychology"]),
                    ("Clinical", ["Counseling Skills", "Therapy Techniques"]),
                    ("Certification", ["M.Phil Clinical Psychology", "RCI Registration"]),
                    ("Career", ["Internship", "Resume", "Interview Preparation"]),
                ],
                "courses": ["M.A Psychology", "Clinical Assessment Techniques", "Psychotherapy Fundamentals"],
                "jobs": ["Trainee Clinical Psychologist", "Mental Health Counselor", "Research Assistant"],
            },
            "Counseling Psychologist": {
                "skills": ["Counseling Skills", "Active Listening", "Empathy", "Communication", "Psychological Assessment"],
                "roadmap": [
                    ("Foundation", ["Psychology Basics", "Human Behavior"]),
                    ("Core", ["Counseling Skills", "Active Listening"]),
                    ("Practice", ["Individual Counseling", "Group Counseling"]),
                    ("Certification", ["M.A/M.Sc Counseling Psychology"]),
                    ("Career", ["Internship", "Resume", "Interview Preparation"]),
                ],
                "courses": ["Counseling Psychology Fundamentals", "Active Listening & Communication", "Group Therapy Techniques"],
                "jobs": ["Counselor", "Wellness Coach", "Helpline Counselor"],
            },
            "Organizational Psychologist (HR)": {
                "skills": ["Human Behavior", "Communication", "Data Analysis", "Employee Assessment", "Problem Solving"],
                "roadmap": [
                    ("Foundation", ["Psychology Basics", "Organizational Behavior"]),
                    ("Core", ["Employee Assessment", "Data Analysis"]),
                    ("Practice", ["Recruitment Psychology", "Training & Development"]),
                    ("Certification", ["M.A Industrial Psychology/MBA-HR"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["Organizational Behavior", "Industrial Psychology", "HR Analytics Basics"],
                "jobs": ["HR Associate", "Talent Assessment Analyst", "Organizational Development Intern"],
            },
            "School Counselor": {
                "skills": ["Counseling Skills", "Child Psychology", "Communication", "Empathy", "Career Guidance Knowledge"],
                "roadmap": [
                    ("Foundation", ["Psychology Basics", "Child Psychology"]),
                    ("Core", ["Counseling Skills", "Career Guidance Knowledge"]),
                    ("Practice", ["Student Assessment", "Parent Communication"]),
                    ("Certification", ["M.A Psychology/Counseling Diploma"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["School Counseling Fundamentals", "Child & Adolescent Psychology", "Career Guidance Techniques"],
                "jobs": ["School Counselor", "Student Wellness Officer", "Career Guidance Counselor"],
            },
            "Psychiatric Social Worker": {
                "skills": ["Counseling Skills", "Case Management", "Empathy", "Communication", "Community Outreach"],
                "roadmap": [
                    ("Foundation", ["Psychology Basics", "Social Work Principles"]),
                    ("Core", ["Case Management", "Counseling Skills"]),
                    ("Practice", ["Community Outreach", "Family Therapy Basics"]),
                    ("Certification", ["MSW Psychiatric Social Work"]),
                    ("Career", ["Internship", "Resume", "Interview Preparation"]),
                ],
                "courses": ["MSW Fundamentals", "Case Management Techniques", "Community Mental Health"],
                "jobs": ["Psychiatric Social Worker", "Community Health Worker", "NGO Program Associate"],
            },
        },
    },

    # ---------------------------------------------------------------
    "media": {
        "label": "Media, Journalism & Communication",
        "interests": ["Journalism", "Content Writing", "Video/Editing", "Public Relations"],
        "careers": {
            "Journalist": {
                "skills": ["Writing Skills", "Research", "Interviewing", "Current Affairs", "Communication"],
                "roadmap": [
                    ("Foundation", ["Writing Skills", "Current Affairs"]),
                    ("Core", ["Research", "Interviewing"]),
                    ("Practice", ["News Reporting", "Editing"]),
                    ("Specialization", ["Investigative Journalism", "Broadcast Journalism"]),
                    ("Career", ["Internship", "Resume", "Interview Preparation"]),
                ],
                "courses": ["Mass Communication & Journalism", "News Writing & Reporting", "Media Ethics"],
                "jobs": ["Trainee Reporter", "News Desk Associate", "Correspondent"],
            },
            "Content Writer": {
                "skills": ["Writing Skills", "SEO", "Research", "Creativity", "Editing", "Communication"],
                "roadmap": [
                    ("Foundation", ["Writing Skills", "Grammar & Style"]),
                    ("Core", ["Research", "SEO"]),
                    ("Practice", ["Blog/Article Writing", "Editing"]),
                    ("Specialization", ["Copywriting", "Technical Writing"]),
                    ("Career", ["Portfolio", "Resume", "Interview Preparation"]),
                ],
                "courses": ["Content Writing Fundamentals", "SEO Writing", "Copywriting Basics"],
                "jobs": ["Junior Content Writer", "Copywriter", "SEO Content Associate"],
            },
            "Video Editor": {
                "skills": ["Adobe Premiere Pro", "After Effects", "Storytelling", "Color Grading", "Creativity"],
                "roadmap": [
                    ("Foundation", ["Storytelling", "Shot Composition"]),
                    ("Tools", ["Adobe Premiere Pro", "After Effects"]),
                    ("Craft", ["Color Grading", "Sound Editing"]),
                    ("Portfolio", ["Editing Projects", "Showreel"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["Video Editing with Premiere Pro", "Motion Graphics with After Effects", "Color Grading Basics"],
                "jobs": ["Junior Video Editor", "Motion Graphics Intern", "YouTube Content Editor"],
            },
            "Public Relations Specialist": {
                "skills": ["Communication", "Writing Skills", "Media Relations", "Crisis Management", "Networking"],
                "roadmap": [
                    ("Foundation", ["Communication", "Writing Skills"]),
                    ("Core", ["Media Relations", "Press Release Writing"]),
                    ("Practice", ["Event Coordination", "Networking"]),
                    ("Specialization", ["Crisis Management", "Brand Reputation"]),
                    ("Career", ["Internship", "Resume", "Interview Preparation"]),
                ],
                "courses": ["Public Relations Fundamentals", "Media Relations & Press Writing", "Crisis Communication"],
                "jobs": ["PR Associate", "Communications Intern", "Media Coordinator"],
            },
            "Social Media Manager": {
                "skills": ["Content Creation", "Social Media Strategy", "Analytics", "Creativity", "Communication"],
                "roadmap": [
                    ("Foundation", ["Content Creation", "Social Media Basics"]),
                    ("Core", ["Social Media Strategy", "Analytics"]),
                    ("Practice", ["Campaign Planning", "Community Management"]),
                    ("Tools", ["Canva", "Scheduling Tools"]),
                    ("Career", ["Portfolio", "Resume", "Interview Preparation"]),
                ],
                "courses": ["Social Media Marketing Fundamentals", "Content Strategy & Analytics", "Canva for Social Media"],
                "jobs": ["Social Media Executive", "Digital Marketing Intern", "Community Manager"],
            },
        },
    },

    # ---------------------------------------------------------------
    "aviation": {
        "label": "Aviation",
        "interests": ["Flying", "Air Traffic Control", "Aircraft Maintenance", "Ground Operations/Cabin Crew"],
        "careers": {
            "Commercial Pilot": {
                "skills": ["Aviation Theory", "Navigation", "Physical Fitness", "Decision Making", "Communication"],
                "roadmap": [
                    ("Foundation", ["Physics", "Mathematics"]),
                    ("Ground School", ["Aviation Theory", "Navigation"]),
                    ("Flight Training", ["Flying Hours", "Simulator Training"]),
                    ("Licensing", ["CPL Exam", "Medical Fitness"]),
                    ("Career", ["Type Rating", "Resume", "Interview Preparation"]),
                ],
                "courses": ["Commercial Pilot License (CPL) Training", "Aviation Meteorology", "Air Navigation"],
                "jobs": ["Trainee First Officer", "Charter Pilot", "Flight Instructor"],
            },
            "Air Traffic Controller": {
                "skills": ["Aviation Regulations", "Communication", "Decision Making", "Attention to Detail", "Mathematics"],
                "roadmap": [
                    ("Foundation", ["Physics", "Mathematics"]),
                    ("Core", ["Aviation Regulations", "Radar Systems"]),
                    ("Training", ["ATC Simulator Training", "Communication Protocols"]),
                    ("Certification", ["ATC License Exam"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["Air Traffic Control Training", "Aviation Regulations & Radar Systems", "Communication for ATC"],
                "jobs": ["Trainee Air Traffic Controller", "Aerodrome Controller", "Approach Controller"],
            },
            "Aircraft Maintenance Engineer": {
                "skills": ["Aircraft Systems", "Mechanical Aptitude", "Troubleshooting", "Safety Standards", "Attention to Detail"],
                "roadmap": [
                    ("Foundation", ["Physics", "Mechanical Basics"]),
                    ("Core", ["Aircraft Systems", "Avionics Basics"]),
                    ("Training", ["AME Licensing Course", "Hangar Training"]),
                    ("Certification", ["DGCA AME License"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["Aircraft Maintenance Engineering (AME) Course", "Aircraft Systems & Avionics", "Aviation Safety Standards"],
                "jobs": ["Trainee AME", "Line Maintenance Technician", "Base Maintenance Engineer"],
            },
            "Cabin Crew": {
                "skills": ["Communication", "Customer Service", "Safety Procedures", "Grooming", "Problem Solving"],
                "roadmap": [
                    ("Foundation", ["Communication", "Customer Service"]),
                    ("Training", ["Safety & Emergency Procedures", "First Aid"]),
                    ("Certification", ["Cabin Crew Training Course"]),
                    ("Practice", ["Grooming Standards", "In-flight Service"]),
                    ("Career", ["Airline Interview", "Resume"]),
                ],
                "courses": ["Cabin Crew Training Course", "Aviation Safety & Emergency Procedures", "Grooming & Customer Service"],
                "jobs": ["Trainee Cabin Crew", "Flight Attendant", "Inflight Service Associate"],
            },
            "Airport Ground Staff": {
                "skills": ["Customer Service", "Communication", "Organization", "Problem Solving", "Safety Awareness"],
                "roadmap": [
                    ("Foundation", ["Communication", "Customer Service"]),
                    ("Core", ["Airport Operations Basics", "Safety Awareness"]),
                    ("Training", ["Check-in & Ticketing", "Baggage Handling Procedures"]),
                    ("Certification", ["Airport Ground Handling Course"]),
                    ("Career", ["Resume", "Interview Preparation"]),
                ],
                "courses": ["Airport Ground Staff Training", "Airline Ticketing & Reservation", "Airport Operations Basics"],
                "jobs": ["Ground Staff Executive", "Check-in Agent", "Baggage Services Associate"],
            },
        },
    },
}


def domain_skills(domain_key):
    """All unique skills mentioned across careers within a domain (sorted)."""
    d = DOMAINS[domain_key]
    return sorted({skill for c in d["careers"].values() for skill in c["skills"]})


def all_domains_summary():
    return [
        {"key": key, "label": val["label"], "interests": val["interests"], "careers": list(val["careers"].keys())}
        for key, val in DOMAINS.items()
    ]


# Backwards-compatible flat views (used by legacy IT-only callers if any)
CAREERS = DOMAINS["it"]["careers"]
SKILLS = domain_skills("it")
