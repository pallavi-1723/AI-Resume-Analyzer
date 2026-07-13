from utils.skills import extract_skills
import streamlit as st
from utils.parser import extract_text

# Page Configuration
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")
st.subheader("Analyze your Resume like an ATS")

st.write("---")

uploaded_file = st.file_uploader(
    "📤 Upload your Resume (PDF)",
    type=["pdf"]
)

if uploaded_file is not None:
    st.success("✅ Resume uploaded successfully!")

    resume_text = extract_text(uploaded_file)

    st.subheader("📄 Extracted Resume Text")

    st.text_area(
        "Resume Content",
        resume_text,
        height=300
    )

    skills = extract_skills(resume_text)

    st.subheader("💼 Detected Skills")

    if skills:
        for skill in skills:
            st.success(skill)
    else:
        st.warning("No skills detected.")