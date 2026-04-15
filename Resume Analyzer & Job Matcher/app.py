import streamlit as st

from content import ABOUT_TEXT, HOW_IT_WORKS
from utils import *


# Page Setup
st.set_page_config(page_title="Resume Analyzer & Job Matcher", page_icon="📄", layout="centered")

st.markdown("""
<h1 style='text-align: center; color: #4CAF50; '>Resume Analyzer and Job Matcher</h1>
""", unsafe_allow_html=True)


st.markdown(""" 
This tool uses TF-IDF (Term Frequency-Inverse Document Frequency) to analyze the importance of words in both the resume and the job description, and cosine similarity to measure how closely they match. It also extracts key skills from the job description to help you understand what employers are looking for.
""")
 

def load_css():
    with open("styles.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()


# UI 
def main():
    menu = st.radio(
    "",
    ["🏠 Home", "ℹ️ About", "⚙️ How it Works"],
    horizontal=True
)
    analyze_button = False

    if menu == "🏠 Home":
        st.header("Upload Your Resume and Job Description")

        if "resume_key" not in st.session_state:
            st.session_state.resume_key = 0

        if"job_desc" not in st.session_state:
            st.session_state.job_desc = ""

        resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf","txt"], key=f"resume_{st.session_state.resume_key}")
        job_description = st.text_area("Paste Job Description", key="job_desc")

        col1,col2 = st.columns(2)

        with col1:
            analyze_button = st.button("Analyze Resume", key="analyze_btn", type="secondary", use_container_width=True)

        with col2:
            clear_button = st.button("Clear",key="clear_btn",type = "primary",use_container_width=True ,on_click=lambda:st.session_state.update({"resume_key":st.session_state.resume_key + 1, "job_desc": ""}))

    elif menu == "ℹ️ About":
        st.header("About")
        st.info(ABOUT_TEXT)


    elif menu == "⚙️ How it Works":
        st.header("How it Works")
        st.write(HOW_IT_WORKS)

    if analyze_button:
        if not resume_file or not job_description.strip():
            st.error("Upload resume and paste job description.")
            st.stop()

        with st.spinner("Analyzing... please wait"):
            resume_text = extract_text_from_pdf(resume_file)

            similarity_score, processed_resume, processed_job_description = calculate_similarity_score(
                resume_text, job_description
            )

            missing = get_missing_keywords(resume_text, job_description)

            try:
                feedback = get_ai_feedback(resume_text, job_description)
            except Exception as e:
                feedback = f"AI feedback unavailable: {e}"

        
        st.markdown("### 📊 Match Score")
        st.metric(label="Resume Match Score", value=f"{similarity_score}%")

        if similarity_score > 80:
            st.success("Excellent Match 🚀")
        elif similarity_score > 50:
            st.warning("Moderate Match ⚠️")
        else:
            st.error("Low Match ❌")

        st.markdown("### Missing Keywords")
        if missing:
            st.write(", ".join(missing))
        else:
            st.success("No major keywords missing!")

        st.markdown("### AI Resume Feedback")
        st.markdown(feedback)


    st.markdown("---")
    st.markdown("<p style='text-align: center; font-size: 12px;'>Created by Syed Farhan 💕</p>", unsafe_allow_html=True)

if __name__ == "__main__":
    main()