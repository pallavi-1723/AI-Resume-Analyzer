import streamlit as st
import re

from utils.parser import extract_text
from utils.skills import extract_skills
from utils.ats import calculate_ats_score
from utils.feedback import generate_feedback

# Page Configuration
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

with st.sidebar:

    st.title("📄 AI Resume Analyzer")

    st.write("### Features")

    st.write("✅ Resume Parsing")
    st.write("✅ Skill Detection")
    st.write("✅ ATS Score")
    st.write("✅ Resume Statistics")
    st.write("✅ Resume Feedback")

    st.write("---")

    st.info("Made with ❤️ using Python & Streamlit")

st.title("📄 AI Resume Analyzer")
st.subheader("Analyze your Resume like an ATS")

st.write("---")

uploaded_file = st.file_uploader(
    "📤 Upload your Resume (PDF)",
    type=["pdf"]
)

if uploaded_file is not None:
    st.success("✅ Resume uploaded successfully!")

    # Extract Resume Text
    resume_text = extract_text(uploaded_file)

    st.subheader("📄 Extracted Resume Text")

    st.text_area(
        "Resume Content",
        resume_text,
        height=300
    )

    # Extract Skills
    skills = extract_skills(resume_text)

    st.subheader("💼 Detected Skills")

    if skills:
        for skill in skills:
            st.success(skill)
    else:
        st.warning("No skills detected.")

    # Calculate ATS Score
    ats_score = calculate_ats_score(
        resume_text,
        skills
    )

    st.subheader("📊 ATS Score")

    st.progress(ats_score / 100)

    st.success(f"ATS Score: {ats_score}/100")
    
    # Resume Rating

    if ats_score >= 90:
        st.success("🟢 Excellent Resume ⭐⭐⭐⭐⭐")

    elif ats_score >= 75:
        st.info("🟡 Good Resume ⭐⭐⭐⭐")

    elif ats_score >= 60:
        st.warning("🟠 Average Resume ⭐⭐⭐")

    else:
        st.error("🔴 Needs Improvement ⭐")
    
    # Resume Statistics
    # ==========================

    st.subheader("📈 Resume Statistics")

    # Total words
    word_count = len(resume_text.split())

    # Total skills
    skill_count = len(skills)

    # Email
    email_found = "Yes ✅" if re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        resume_text
    ) else "No ❌"

    # Phone
    phone_found = "Yes ✅" if re.search(
        r"\b\d{10}\b",
        resume_text
    ) else "No ❌"

    col1, col2 = st.columns(2)

    with col1:
        st.metric("📄 Total Words", word_count)
        st.metric("💼 Skills", skill_count)

    with col2:
        st.metric("📧 Email", email_found)
        st.metric("📱 Phone", phone_found)
        
    #Resume Feedback   
    st.subheader("📋 Resume Feedback")

    feedback = generate_feedback(
        resume_text,
        skills
    )

    for item in feedback:
        st.write(item)
        
    # Generate Report
    # ==========================

    report = f"""
    AI Resume Analyzer Report
    ==========================

    ATS Score: {ats_score}/100

    Total Words: {word_count}
    Total Skills: {skill_count}

    Detected Skills:
    {', '.join(skills)}

    Feedback:
    """

    for item in feedback:
        report += f"- {item}\n"

    st.download_button(
        label="📥 Download ATS Report",
        data=report,
        file_name="ATS_Report.txt",
        mime="text/plain"
    )
        
    st.write("---")
    st.caption("🚀 Developed by Pallavi Kumari | AI Resume Analyzer | 2026")