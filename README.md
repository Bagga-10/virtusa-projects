# Virtusa Project Portfolio

This repository workspace contains three independent projects developed for learning and demonstration across Java web development, SQL analytics, and Python AI applications.

## Projects Included

## 1) Library Management System

Location: `LibraryManagementSystem/`

A Java Servlet + JSP based web application for managing day-to-day library operations.

### Highlights

- Session-based login and logout
- Dashboard with counts for books, users, assigned books, and returned books
- CRUD-style flows for books and users
- Book issue and return tracking with due-date status
- Route protection using `AuthFilter`

### Tech Stack

- Java (Servlet API 4.0)
- JSP + JSTL
- JDBC
- MySQL
- Apache Tomcat 9+

### Quick Start

1. Create MySQL database: `library_db`.
2. Add required tables: `users`, `books`, `book_issued`.
3. Update DB credentials in `src/main/java/com/lms/util/DbUtil.java`.
4. Deploy `LibraryManagementSystem` on Tomcat.
5. Open: `http://localhost:8080/LibraryManagementSystem/`.

Read more: `LibraryManagementSystem/README.md`

## 2) Online Retail Sales Analysis Database

Location: `Online Retail Sales Analysis Database/`

An SQL project for retail data modeling and analytical reporting using sample transactional data.

### Highlights

- Relational schema for customers, products, orders, and order items
- Data integrity using keys and constraints
- Ready-to-run analytics queries for revenue, customers, categories, and trends
- Useful for BI/reporting practice

### Core Files

- `schema.sql` - schema creation
- `data.sql` - sample data insertion
- `queries.sql` - analytical query set

### Quick Start

1. Run schema:
   `mysql -u root -p < schema.sql`
2. Load sample data:
   `mysql -u root -p online_retail < data.sql`
3. Execute analytics:
   `mysql -u root -p online_retail < queries.sql`

Read more: `Online Retail Sales Analysis Database/README.md`

## 3) Resume Analyzer & Job Matcher

Location: `Resume Analyzer & Job Matcher/`

A Streamlit web application that compares resumes against job descriptions and provides scoring, missing keywords, and AI-based feedback.

### Highlights

- Resume upload support (`.pdf`, `.txt`)
- Job description matching with percentage score
- Missing keyword extraction
- AI feedback using Google Gemini
- Clean interactive interface built with Streamlit

### Tech Stack

- Python 3
- Streamlit
- scikit-learn (TF-IDF + cosine similarity)
- NLTK
- PyPDF2
- Google Generative AI

### Quick Start

1. Open project folder: `Resume Analyzer & Job Matcher/`
2. Install dependencies:
   `pip install -r requirements.txt`
3. Add `.env` with:
   `GEMINI_API_KEY=your_api_key_here`
4. Run app:
   `streamlit run app.py`

Read more: `Resume Analyzer & Job Matcher/README.md`

## Suggested Learning Path

1. Start with the SQL analytics project to understand data structure and reporting.
2. Move to the Java web app to practice MVC-style backend and session flow.
3. Finish with the Python Streamlit app to explore NLP and AI integration.

## Notes

- These projects are independent and can be run separately.
- Each project folder contains its own detailed README and setup instructions.