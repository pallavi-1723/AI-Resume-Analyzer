def generate_feedback(resume_text, skills):

    feedback = []

    text = resume_text.lower()

    # Email
    if "@" in resume_text:
        feedback.append("✅ Email detected")
    else:
        feedback.append("❌ Add your email address")

    # Phone
    import re
    if re.search(r"\b\d{10}\b", resume_text):
        feedback.append("✅ Phone number detected")
    else:
        feedback.append("❌ Add your phone number")

    # Skills
    if len(skills) >= 5:
        feedback.append("✅ Good number of technical skills")
    else:
        feedback.append("⚠ Add more technical skills")

    # Projects
    if "project" in text:
        feedback.append("✅ Projects section found")
    else:
        feedback.append("⚠ Add projects")

    # Experience
    if "experience" in text or "internship" in text:
        feedback.append("✅ Experience/Internship found")
    else:
        feedback.append("⚠ Add internship or experience")

    # GitHub
    if "github" in text:
        feedback.append("✅ GitHub profile found")
    else:
        feedback.append("⚠ Add GitHub profile")

    # LinkedIn
    if "linkedin" in text:
        feedback.append("✅ LinkedIn profile found")
    else:
        feedback.append("⚠ Add LinkedIn profile")

    return feedback