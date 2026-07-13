SKILLS = [
    "Python",
    "Java",
    "C",
    "C++",
    "HTML",
    "CSS",
    "JavaScript",
    "React",
    "Node.js",
    "Express",
    "MongoDB",
    "MySQL",
    "SQL",
    "Git",
    "GitHub",
    "Streamlit",
    "Pandas",
    "NumPy",
    "Machine Learning",
    "Deep Learning",
    "NLP",
    "Flask",
    "Django"
]


def extract_skills(text):
    detected = []

    text = text.lower()

    for skill in SKILLS:
        if skill.lower() in text:
            detected.append(skill)

    return detected