import streamlit as st
from resume_parser import extract_text_from_pdf
from analyzer import calculate_keyword_match, generate_basic_feedback

st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

st.title("AI Resume Analyzer")
st.write("Upload your resume and paste a job description to analyze how well they match.")

uploaded_resume = st.file_uploader("Upload your resume PDF", type=["pdf"])

job_description = st.text_area(
    "Paste the job description here",
    height=250
)

if st.button("Analyze Resume"):
    if uploaded_resume is None:
        st.error("Please upload a resume PDF.")
    elif job_description.strip() == "":
        st.error("Please paste a job description.")
    else:
        resume_text = extract_text_from_pdf(uploaded_resume)

        score, found_keywords, missing_keywords = calculate_keyword_match(
            resume_text,
            job_description
        )

        feedback = generate_basic_feedback(score, missing_keywords)

        st.subheader("ATS Match Score")
        st.metric(label="Resume Match Score", value=f"{score}%")

        st.subheader("Keywords Found")
        if found_keywords:
            st.write(", ".join(found_keywords))
        else:
            st.write("No major keywords found.")

        st.subheader("Missing Keywords")
        if missing_keywords:
            st.write(", ".join(missing_keywords))
        else:
            st.write("No major missing keywords found.")

        st.subheader("Feedback")
        for item in feedback:
            st.write("- " + item)

        with st.expander("Extracted Resume Text"):
            st.write(resume_text)