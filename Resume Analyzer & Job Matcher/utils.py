import PyPDF2
import re
import google.generativeai as genai
import os
from dotenv import load_dotenv

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize


#  AI SETUP 
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

#  NLTK Resources
nltk.download("punkt")
nltk.download("stopwords")


# FUNCTIONS 

def extract_text_from_pdf(uploaded_file):
    try:
        pdf_reader = PyPDF2.PdfReader(uploaded_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()
        return text
    except Exception as e:
        return " "


def clean_text(text):
    text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.lower()


def remove_stopwords(text):
    stop_words = set(stopwords.words("english"))
    word_tokens = word_tokenize(text)
    filtered_text = [word for word in word_tokens if word not in stop_words]
    return " ".join(filtered_text)


def calculate_similarity_score(resume_text, job_description):
    processed_resume = remove_stopwords(clean_text(resume_text))
    processed_job_description = remove_stopwords(clean_text(job_description))
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform([processed_resume, processed_job_description])
    similarity_score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0] * 100
    return round(similarity_score, 2), processed_resume, processed_job_description


def get_missing_keywords(resume, job_desc):
    resume_words = set(remove_stopwords(clean_text(resume)).split())
    job_words = set(remove_stopwords(clean_text(job_desc)).split())

    missing = job_words - resume_words
    return list(missing)[:20]


def get_ai_feedback(resume_text, job_desc):
    model = genai.GenerativeModel("gemini-2.0-flash")

    prompt = f"""
    Analyze this resume against the job description.

    Give:
    1. Clarity
    2. Skill Presentation
    3. Experience Description
    4. Specific improvements for {job_desc if job_desc else "general job descriptions"}
    5. Short summary of strengths and weaknesses

    Resume:
    {resume_text}
    
    Job Description:
    {job_desc}

    Please provide your analysis in a clear, structured format with actionable feedback.
    """

    response = model.generate_content(
        prompt,
        generation_config={
            "max_output_tokens": 2000,
            "temperature": 0.7,
            "top_p": 0.9,
            "top_k": 40
        }
    )

    return response.text