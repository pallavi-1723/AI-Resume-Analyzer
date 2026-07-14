import re

def calculate_ats_score(text, skills):

    score = 0

    # Email
    if re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text):
        score += 10

    # Phone
    if re.search(r"\b\d{10}\b", text):
        score += 10

    # Skills
    if len(skills) >= 5:
        score += 20
    elif len(skills) >= 3:
        score += 10

    # Education
    education_keywords = [
        "bca",
        "mca",
        "b.tech",
        "bachelor",
        "master",
        "university",
        "college"
    ]

    if any(word in text.lower() for word in education_keywords):
        score += 15

    # Projects
    if "project" in text.lower():
        score += 15

    # Experience
    if (
        "experience" in text.lower()
        or "internship" in text.lower()
    ):
        score += 10

    # GitHub
    if "github" in text.lower():
        score += 10

    # LinkedIn
    if "linkedin" in text.lower():
        score += 10

    return score