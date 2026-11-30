import streamlit as st
import pandas as pd
from pathlib import Path
from src.data_pipeline import load_jobs, prepare_jobs
from src.recommender import recommend_jobs, predict_role, skill_gap
from src.resume_parser import extract_resume_text, extract_skills
from src.database import init_db, save_analysis, get_history

st.set_page_config(page_title="Career Intelligence Platform", page_icon="🎯", layout="wide")
init_db()

st.title("🎯 AI-Powered Career Intelligence Platform")
st.caption("Resume analysis • Job matching • Skill-gap analysis • Career recommendations")

jobs = prepare_jobs(load_jobs())

with st.sidebar:
    st.header("About")
    st.write("A B.Tech-ready starter project combining data preparation, machine learning, analytics and AI applications.")
    st.write("Dataset: sample job postings bundled in `data/jobs.csv`.")
    st.info("For real-world deployment, replace the sample dataset with a licensed job-market dataset or your own collected data.")

tab1, tab2, tab3, tab4 = st.tabs(["Resume Analyzer", "Explore Jobs", "Skill Gap", "Admin / Pipeline"])

with tab1:
    st.subheader("Analyze your resume")
    uploaded = st.file_uploader("Upload resume (PDF or TXT)", type=["pdf", "txt"])
    manual_skills = st.text_input("Or enter skills manually (comma-separated)", placeholder="Python, SQL, Pandas, Machine Learning")
    resume_text = ""
    if uploaded:
        suffix = Path(uploaded.name).suffix.lower()
        raw = uploaded.getvalue()
        if suffix == ".pdf":
            resume_text = extract_resume_text(raw)
        else:
            resume_text = raw.decode("utf-8", errors="ignore")
        st.text_area("Extracted resume text", resume_text[:5000], height=150)
    skills = extract_skills(resume_text + " " + manual_skills)
    if skills:
        st.write("**Detected skills:**", ", ".join(sorted(skills)))
        role, confidence = predict_role(skills)
        st.metric("Predicted career track", role, f"Model confidence: {confidence:.0%}")
        recs = recommend_jobs(skills, jobs, top_n=5)
        st.subheader("Best matching jobs")
        if not recs.empty:
            st.dataframe(recs[["title", "company", "location", "match_score", "required_skills"]], use_container_width=True)
            gaps = skill_gap(skills, recs.iloc[0]["required_skills"])
            st.write("**Skills to improve for your top match:**", ", ".join(gaps) if gaps else "You match all listed skills.")
            save_analysis(", ".join(sorted(skills)), role, float(confidence))
    else:
        st.info("Upload a resume or enter skills to see career recommendations.")

with tab2:
    st.subheader("Job catalogue")
    q = st.text_input("Search job title, company, location or skill")
    view = jobs.copy()
    if q:
        view = view[view.astype(str).apply(lambda col: col.str.contains(q, case=False, na=False)).any(axis=1)]
    st.dataframe(view, use_container_width=True, hide_index=True)

with tab3:
    st.subheader("Skill-gap planner")
    current = st.text_input("Your current skills", "Python, SQL, Pandas")
    target = st.selectbox("Target role", sorted(jobs["title"].unique()))
    target_row = jobs[jobs["title"] == target].iloc[0]
    current_set = extract_skills(current)
    required = [x.strip() for x in target_row["required_skills"].split(",")]
    missing = skill_gap(current_set, target_row["required_skills"])
    st.write("**Required skills:**", ", ".join(required))
    st.write("**Your missing skills:**", ", ".join(missing) if missing else "No gaps in this sample role.")
    if missing:
        st.write("**Suggested learning order:**")
        for i, skill in enumerate(missing, 1):
            st.write(f"{i}. Learn {skill} fundamentals, complete a small project, then add it to your portfolio.")

with tab4:
    st.subheader("Platform administration")
    st.write("The starter pipeline loads the CSV, validates required columns, normalizes text and removes duplicate records.")
    st.metric("Available job records", len(jobs))
    st.metric("Unique job roles", jobs["title"].nunique())
    st.subheader("Recent analysis history")
    history = get_history()
    if history:
        st.dataframe(pd.DataFrame(history, columns=["ID", "Skills", "Predicted role", "Confidence", "Created at"]), use_container_width=True)
    else:
        st.caption("No analyses saved yet.")
    st.download_button("Download cleaned jobs CSV", jobs.to_csv(index=False).encode("utf-8"), "cleaned_jobs.csv", "text/csv")

st.divider()
st.caption("Academic prototype. Job-match scores are similarity estimates, not hiring probabilities or guarantees.")
