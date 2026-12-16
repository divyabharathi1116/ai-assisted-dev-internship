# Rule-based Class 12 Student Career Roadmap Advisor engine.
# Note: All recommendations are rule-based guidance, not guaranteed admission or job outcomes.

VALID_STREAMS = ("Science (PCM)", "Science (PCB)", "Commerce", "Arts / Humanities", "Vocational / Diploma")
VALID_INTERESTS = (
    "Software & Technology",
    "Healthcare & Medicine",
    "Business & Finance",
    "Design & Media",
    "Teaching & Research",
    "Public Service & Law",
)
VALID_BUDGETS = ("Low (Free / Govt Colleges)", "Medium (State / Aided)", "Flexible (Private / Any)")


PATHWAY_RULES = {
    ("Science (PCM)", "Software & Technology"): {
        "pathway_title": "Software Engineering & Applied AI Track",
        "degree_options": [
            "B.Tech / B.E. in Computer Science or IT",
            "BCA + MCA (cost-effective route)",
            "B.Sc. in Computer Science / Data Science",
        ],
        "target_roles": ["Junior Software Developer", "Web Developer", "Data Analyst"],
        "entrance_exams": ["JEE Main", "State Engineering CET", "CUET (for Central Universities)"],
        "roadmap_steps": [
            "Months 1-6: Strengthen Python or JavaScript fundamentals, Git basics, and problem solving.",
            "Years 1-3: Build 3 small web/API projects, learn SQL databases, and complete a summer internship.",
            "Final Year: Practice technical interviews, document projects on GitHub, and apply for entry-level roles.",
        ],
        "skills": ["Python / JavaScript", "HTML, CSS & SQL", "Git & GitHub", "Problem Solving"],
    },
    ("Science (PCB)", "Healthcare & Medicine"): {
        "pathway_title": "Clinical Healthcare & Allied Medical Track",
        "degree_options": [
            "MBBS / BDS (via NEET UG)",
            "B.Sc. Nursing or B.Pharm (Pharmacy)",
            "BPT (Physiotherapy) or Allied Health Sciences",
        ],
        "target_roles": ["Medical Officer (post-degree)", "Clinical Pharmacist", "Physiotherapist / Lab Specialist"],
        "entrance_exams": ["NEET UG", "State Paramedical / Nursing CET", "CUET"],
        "roadmap_steps": [
            "Months 1-6: Prepare NCERT Biology/Chemistry thoroughly and research govt seat cut-offs.",
            "Years 1-3: Focus on anatomy, pharmacology, lab rotations, and patient communication.",
            "Final Year: Complete mandatory clinical internship and apply for hospital or licensing exams.",
        ],
        "skills": ["Biology & Chemistry Fundamentals", "Lab Safety", "Patient Communication", "Clinical Record Keeping"],
    },
    ("Commerce", "Business & Finance"): {
        "pathway_title": "Accounting, Finance & Business Management Track",
        "degree_options": [
            "B.Com (Honours / Accounting & Finance)",
            "BBA (Business Administration)",
            "CA / CMA / CS alongside B.Com",
        ],
        "target_roles": ["Accounts Executive", "Financial Analyst", "Business Operations Associate"],
        "entrance_exams": ["CUET UG", "IPMAT / NPAT (for BBA)", "CA Foundation"],
        "roadmap_steps": [
            "Months 1-6: Master core accounting principles, spreadsheet formulas (Excel/Sheets), and CUET prep.",
            "Years 1-3: Learn GST/taxation basics, financial modeling, and take a local firm internship.",
            "Final Year: Build a finance case portfolio or clear intermediate professional exam papers.",
        ],
        "skills": ["Spreadsheets & Tally", "Financial Accounting", "Business Communication", "Basic SQL / BI"],
    },
    ("Arts / Humanities", "Public Service & Law"): {
        "pathway_title": "Law, Policy & Civil Services Foundation Track",
        "degree_options": [
            "BA LL.B (5-year integrated law)",
            "BA in Political Science / Economics / Public Policy",
            "BA + LL.B (3-year post-graduation route)",
        ],
        "target_roles": ["Legal Associate", "Policy Research Assistant", "Civil Services Aspirant"],
        "entrance_exams": ["CLAT / AILET (for Law)", "CUET UG", "State Law CET"],
        "roadmap_steps": [
            "Months 1-6: Practice legal reasoning, reading comprehension, and current affairs summaries.",
            "Years 1-3: Participate in moot courts, legal aid clinics, or policy internships.",
            "Final Year: Specialize in corporate/public law or begin structured UPSC/State PSC preparation.",
        ],
        "skills": ["Critical Reading", "Legal Writing", "Structured Research", "Public Speaking"],
    },
    ("Arts / Humanities", "Design & Media"): {
        "pathway_title": "UI/UX Design, Digital Media & Communication Track",
        "degree_options": [
            "B.Des (Bachelor of Design)",
            "BA in Journalism & Mass Communication",
            "B.Sc. in Multimedia & Animation",
        ],
        "target_roles": ["Junior UI/UX Designer", "Content Strategist", "Visual Designer"],
        "entrance_exams": ["UCEED / NID DAT (for B.Des)", "CUET UG"],
        "roadmap_steps": [
            "Months 1-6: Learn typography, color contrast, accessibility basics, and create 2 mock redesigns.",
            "Years 1-3: Build a visual portfolio, learn Figma & HTML/CSS basics, and freelance for student clubs.",
            "Final Year: Publish case studies showing problem -> wireframe -> user feedback -> final design.",
        ],
        "skills": ["Wireframing & Figma", "Accessibility Basics", "Visual Storytelling", "HTML & CSS Basics"],
    },
    ("Vocational / Diploma", "Software & Technology"): {
        "pathway_title": "Practical Diploma & Rapid Technical Entry Track",
        "degree_options": [
            "3-Year Polytechnic Diploma in CS / IT (with lateral entry to B.Tech later)",
            "B.Voc in Software Development",
            "NSQF / ITI + Industry Apprenticeship",
        ],
        "target_roles": ["IT Support Technician", "Junior QA Tester", "Web Maintenance Assistant"],
        "entrance_exams": ["State Polytechnic Entrance Test", "Apprenticeship Portal Assessments"],
        "roadmap_steps": [
            "Months 1-6: Learn computer hardware/networking basics, Linux commands, and Python scripting.",
            "Years 1-2: Complete hands-on lab builds and apply for NAPS/industry apprenticeships.",
            "Year 3+: Enter full-time technical support/QA or take lateral entry into B.Tech.",
        ],
        "skills": ["PC & Network Troubleshooting", "Basic Python / Bash", "Software Testing", "Documentation"],
    },
}


LEARNING_RESOURCES = [
    {
        "title": "NPTEL / SWAYAM Free Courses",
        "category": "Academic",
        "url": "https://swayam.gov.in/",
        "description": "Government-backed free college-level courses in engineering, commerce, and humanities.",
    },
    {
        "title": "National Career Service (NCS) Portal",
        "category": "Career Guidance",
        "url": "https://www.ncs.gov.in/",
        "description": "Official Indian portal for career profiles, skill programs, and entry-level opportunities.",
    },
    {
        "title": "freeCodeCamp Responsive & Python Curriculum",
        "category": "Technology",
        "url": "https://www.freecodecamp.org/",
        "description": "Free hands-on interactive coding lessons for web development and Python.",
    },
    {
        "title": "MDN Web Docs",
        "category": "Technology",
        "url": "https://developer.mozilla.org/",
        "description": "Official beginner-friendly documentation for HTML, CSS, JavaScript, and web accessibility.",
    },
    {
        "title": "National Scholarship Portal (NSP)",
        "category": "Scholarships",
        "url": "https://scholarships.gov.in/",
        "description": "Central portal for verifying central and state education scholarships in India.",
    },
]


def validate_student_input(data):
    """Validate and clean student form input. Returns (cleaned_dict, errors_list)."""
    errors = []

    student_name = str(data.get("student_name", "")).strip()
    if not student_name:
        errors.append("Student name is required.")
    elif len(student_name) > 80:
        errors.append("Student name must be 80 characters or fewer.")

    stream = str(data.get("stream", "")).strip()
    if stream not in VALID_STREAMS:
        errors.append("Please select a valid Class 12 stream.")

    interest = str(data.get("interest", "")).strip()
    if interest not in VALID_INTERESTS:
        errors.append("Please select a valid primary interest area.")

    budget = str(data.get("budget", "")).strip()
    if budget not in VALID_BUDGETS:
        errors.append("Please select a valid education budget option.")

    raw_percentage = str(data.get("percentage", "")).strip()
    percentage = None
    if not raw_percentage:
        errors.append("Class 12 percentage is required.")
    else:
        try:
            percentage = float(raw_percentage)
            if percentage < 0 or percentage > 100:
                errors.append("Percentage must be between 0 and 100.")
        except ValueError:
            errors.append("Percentage must be a valid number (for example, 78.5).")

    cleaned = {
        "student_name": student_name,
        "stream": stream,
        "interest": interest,
        "budget": budget,
        "percentage": round(percentage, 2) if percentage is not None else 0.0,
    }
    return cleaned, errors


def build_career_roadmap(student_data):
    """Generate a rule-based career roadmap from validated student input."""
    cleaned, errors = validate_student_input(student_data)
    if errors:
        raise ValueError(" ".join(errors))

    stream = cleaned["stream"]
    interest = cleaned["interest"]
    budget = cleaned["budget"]
    percentage = cleaned["percentage"]

    rule = PATHWAY_RULES.get((stream, interest))
    if rule is None:
        # Fallback rule when stream and interest are a cross-disciplinary combination.
        rule = {
            "pathway_title": f"Cross-Disciplinary {interest} Transition Track",
            "degree_options": [
                f"Bachelor's degree aligned with {interest} (check CUET eligibility)",
                "Skill certification / Diploma bridged alongside core graduation",
                "Bridge foundation course for students switching from " + stream,
            ],
            "target_roles": [
                f"Entry-Level {interest.split('&')[0].strip()} Trainee",
                "Research / Operations Coordinator",
                "Junior Project Assistant",
            ],
            "entrance_exams": ["CUET UG (open across many interdisciplinary programmes)", "University-specific Aptitude Tests"],
            "roadmap_steps": [
                f"Months 1-6: Confirm subject eligibility for {interest} programmes after {stream}.",
                "Years 1-3: Complete core degree coursework plus 2 practical portfolio projects.",
                "Final Year: Complete an internship to prove applied skills beyond Class 12 stream.",
            ],
            "skills": ["Structured Writing", "Spreadsheet Literacy", "Domain Fundamentals", "Team Collaboration"],
        }

    if percentage >= 85:
        eligibility_note = (
            f"Strong score ({percentage}%): competitive for top government and merit-scholarship seats "
            "if paired with entrance exam preparation."
        )
    elif percentage >= 60:
        eligibility_note = (
            f"Solid foundation ({percentage}%): eligible for most degree, diploma, and entrance-based pathways. "
            "Focus on entrance prep and practical portfolio projects."
        )
    else:
        eligibility_note = (
            f"Building foundation ({percentage}%): prioritize skill-focused diplomas, state colleges, "
            "and portfolio/apprenticeship routes where practical output matters."
        )

    if "Low" in budget:
        budget_tip = (
            "Budget tip: Prioritize Central/State Govt colleges via CUET/State CET, NPTEL free courses, "
            "and check NSP scholarships early."
        )
    elif "Medium" in budget:
        budget_tip = (
            "Budget tip: Compare state/aided university fees against placement support before paying extra "
            "for private coaching or hostels."
        )
    else:
        budget_tip = (
            "Budget tip: Verify accreditation (NAAC/NIRF/AICTE) and alumni outcomes rather than choosing "
            "a private college solely on marketing."
        )

    return {
        "student_name": cleaned["student_name"],
        "stream": stream,
        "interest": interest,
        "budget": budget,
        "percentage": percentage,
        "pathway_title": rule["pathway_title"],
        "degree_options": list(rule["degree_options"]),
        "target_roles": list(rule["target_roles"]),
        "entrance_exams": list(rule["entrance_exams"]),
        "roadmap_steps": list(rule["roadmap_steps"]),
        "skills": list(rule["skills"]),
        "eligibility_note": eligibility_note,
        "budget_tip": budget_tip,
        "disclaimer": (
            "Rule-based guidance only: verify college eligibility rules, fees, and entrance dates on official websites."
        ),
    }
