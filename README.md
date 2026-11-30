# AI-Powered Career Intelligence Platform

A B.Tech CSE (Data Science) project prototype demonstrating data engineering, data preparation, machine learning, analytics and AI applications.

## Features
- Resume text extraction from PDF and TXT files
- Skill extraction using a configurable skill dictionary
- Career-track prediction using a transparent skill-overlap baseline
- Job recommendations using TF-IDF and cosine similarity
- Skill-gap analysis and learning suggestions
- CSV data preparation and validation
- SQLite history for analyzed profiles
- Streamlit dashboard and cleaned-data export

## 1. Requirements
- Python 3.10 or newer
- Internet connection for installing dependencies
- VS Code or PyCharm (optional)

## 2. Setup (Windows PowerShell)
```powershell
cd career_intelligence_platform
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

## 3. Run
```powershell
streamlit run app.py
```
Open the local URL printed in the terminal (usually http://localhost:8501).

## 4. Project workflow
1. Data ingestion: load job records from `data/jobs.csv`.
2. Data validation: verify required columns.
3. Data preparation: handle missing values, normalize text and remove duplicates.
4. Resume parsing: extract text from PDF/TXT.
5. Feature extraction: identify known skills from the text.
6. ML/NLP matching: vectorize job skills with TF-IDF and calculate cosine similarity.
7. Career classification: compare extracted skills with role skill profiles.
8. Persistence: save analysis history in SQLite.
9. Visualization: present recommendations and skill gaps in Streamlit.

## 5. Folder structure
```text
career_intelligence_platform/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   └── jobs.csv
└── src/
    ├── __init__.py
    ├── data_pipeline.py
    ├── recommender.py
    ├── resume_parser.py
    └── database.py
```

## 6. Test it
Try entering:
`Python, SQL, Pandas, NumPy, Machine Learning, Statistics`
You should see a Data Scientist-oriented profile and matching job listings.

## 7. Important academic limitations
- The bundled CSV is a small demonstration dataset, not live job-market data.
- Skill extraction uses a keyword dictionary. Expand it and evaluate precision/recall.
- Career-track prediction is an interpretable baseline, not a validated production classifier.
- Similarity scores are ranking scores, not probabilities of getting hired.
- Scanned PDFs require OCR; this starter handles text-based PDFs.
- Do not upload confidential personal information to an untrusted deployment.

## 8. Suggested extensions for a high-quality final-year submission
1. Replace sample jobs with a larger, legally usable dataset.
2. Label training examples and train/evaluate a supervised classifier (Random Forest, XGBoost).
3. Add cross-validation, confusion matrix, precision, recall and F1-score.
4. Add Apache Airflow orchestration and PostgreSQL.
5. Add authentication and role-based admin access.
6. Add a RAG career assistant with verified course and job resources.
7. Containerize with Docker and deploy to a cloud platform.
8. Add unit tests, logging, monitoring and model versioning.

## 9. Report outline
Abstract; Introduction; Problem Statement; Literature Survey; Existing System; Proposed System; Requirements; Architecture; Dataset; Data Preprocessing; Algorithms; Implementation; Results and Evaluation; Security and Privacy; Limitations; Future Scope; Conclusion; References.

# 🎯 AI-Powered Career Intelligence Platform

An intelligent career recommendation system designed to help job seekers identify suitable career opportunities based on their resume, skills, and professional interests.

### 🚀 Key Features
- 📄 Resume Analysis (PDF and TXT)
- 🧠 Automatic Skill Extraction
- 🎯 Career Path Prediction
- 💼 AI-Based Job Recommendations
- 📊 Skill Gap Analysis
- 📚 Personalized Learning Suggestions
- 🗄️ SQLite Database for Analysis History
- 📈 Interactive Streamlit Dashboard

### 🛠️ Technologies Used
- Python
- Machine Learning
- Natural Language Processing (NLP)
- Scikit-learn
- Pandas
- Streamlit
- SQLite

### 🎯 Objective
To build an intelligent career guidance platform that connects users' existing skills with suitable job opportunities and helps them identify the skills needed to achieve their career goals.
