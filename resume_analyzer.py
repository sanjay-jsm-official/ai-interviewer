def analyze_resume(resume_text):

    skills_list = [
    "Python",
    "PHP",
    "Laravel",
    "WordPress",
    "Joomla",
    "MySQL",
    "FastAPI",
    "Django",
    "JavaScript",
    "jQuery",
    "HTML",
    "CSS",
    "React Native",
    "CodeIgniter",
    "Full stack development",
    "Vue.js",
    "Yii Framework",
    "SQL Server",
    "Bootstrap 5",
    "OOP",
    "Google Cloud",
    "Cloudflare",
    "NumPy",
    "Pandas",
    "Scikit-learn",
    "Machine Learning",
    "Docker",
    "Kubernetes",
    "Git",
    "REST API"
]

    found_skills = []

    for skill in skills_list:

        if skill.lower() in resume_text.lower():
            found_skills.append(skill)

    return {
        "skills": found_skills
    }
