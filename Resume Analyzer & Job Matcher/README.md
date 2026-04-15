# Resume Analyzer & Job Matcher

## Overview

Resume Analyzer & Job Matcher is an intelligent web application that helps job seekers optimize their resumes by comparing them against job descriptions. Using advanced NLP techniques and AI-powered feedback, it identifies skill gaps, missing keywords, and provides actionable suggestions for improvement.

## Features

✅ **Resume Analysis** - Upload your resume (PDF or TXT) for analysis  
✅ **Job Description Matching** - Paste any job description for comparison  
✅ **Match Score** - Get a similarity score between your resume and job description  
✅ **Missing Keywords** - Identify important skills and keywords you need to add  
✅ **AI-Powered Feedback** - Receive detailed feedback using Google Gemini AI  
✅ **Clean UI** - User-friendly Streamlit interface with intuitive navigation  
✅ **Real-time Processing** - Fast analysis and results generation

## Tech Stack

### Backend & Framework

- **Streamlit** - Web application framework
- **Python 3.x** - Programming language

### NLP & Machine Learning

- **scikit-learn** - TF-IDF Vectorizer and cosine similarity
- **NLTK** - Natural Language Toolkit for text processing
- **PyPDF2** - PDF file parsing and text extraction

### AI Integration

- **Google Generative AI (Gemini 2.0 Flash)** - AI feedback generation
- **python-dotenv** - Environment variable management

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Google Gemini API key (free tier available)

### Setup Steps

1. **Clone or navigate to the project directory:**

   ```bash
   cd "Resume Analyzer & Job Matcher"
   ```

2. **Create a virtual environment (optional but recommended):**

   ```bash
   python -m venv myenv

   # Activate virtual environment
   # On Windows:
   myenv\Scripts\activate
   # On macOS/Linux:
   source myenv/bin/activate
   ```

3. **Install required packages:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   Create a `.env` file in the project directory:

   ```
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

   Get your Gemini API key from: https://aistudio.google.com/app/apikey

5. **Run the application:**
   ```bash
   streamlit run app.py
   ```

The application will open in your default browser at `http://localhost:8501`

## Usage

### Step 1: Home Page

- Upload your resume (PDF or TXT format)
- Paste the job description you're interested in
- Click "Analyze Resume" to start the analysis

### Step 2: View Results

The analysis provides:

- **Match Score** - Percentage similarity between your resume and job description (0-100%)
- **Match Quality** - Visual indicator (Excellent >80%, Moderate 50-80%, Low <50%)
- **Missing Keywords** - Up to 20 most important keywords from the job description not found in your resume
- **AI Feedback** - Detailed recommendations based on:
  - Clarity of your resume
  - Skill presentation
  - Experience description quality
  - Job-specific improvements
  - Summary of strengths and weaknesses

### Step 3: Clear & Retry

Click "Clear" to reset the form and analyze another resume or job description.


## How It Works

### 1. Text Extraction

- PDF resumes are parsed using PyPDF2
- Text is extracted from all pages
- Plain text files are read directly

### 2. Text Processing

- **Cleaning**: Remove special characters, normalize whitespace, convert to lowercase
- **Stopword Removal**: Filter out common English words (the, and, is, etc.)
- **Tokenization**: Break text into individual words

### 3. Similarity Calculation

- **TF-IDF Vectorization**: Convert text to numerical vectors representing word importance
- **Cosine Similarity**: Calculate angle between resume and job description vectors
- **Score Normalization**: Convert to percentage (0-100%)

Formula:
$$\text{Similarity} = \frac{\vec{A} \cdot \vec{B}}{|\vec{A}| \times |\vec{B}|} \times 100$$

### 4. Keyword Extraction

- Identify all unique words in job description (after cleaning)
- Find which words are missing from resume
- Return top 20 most relevant missing keywords

### 5. AI Feedback

- Uses Google Gemini 2.0 Flash model
- Analyzes resume clarity, skill presentation, and experience description
- Provides job-specific improvement suggestions
- Generates actionable feedback


## Limitations

- Maximum 20 missing keywords displayed
- Resume must be in PDF or TXT format
- Requires active internet for AI feedback
- Gemini API rate limits apply
- Analysis quality depends on input quality

**Happy Job Hunting! 🚀**

Optimize your resume and land your dream job with Resume Analyzer & Job Matcher!
