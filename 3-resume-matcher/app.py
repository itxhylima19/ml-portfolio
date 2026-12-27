"""Run: streamlit run app.py"""
import streamlit as st
from matcher import analyse

st.title("Resume - Job Matcher")
cv = st.text_area("Paste your CV text", height=200)
job = st.text_area("Paste the job description", height=200)

if st.button("Check match"):
    if not cv.strip() or not job.strip():
        st.warning("Please paste both texts.")
    else:
        result = analyse(cv, job)
        a, b = st.columns(2)
        a.metric("Skill match", f"{result['skill_match']:.0%}")
        b.metric("Text similarity", f"{result['text_similarity']:.0%}")
        st.write("**Matched skills:**", ", ".join(result["matched"]) or "none")
        st.write("**Missing skills:**", ", ".join(result["missing"]) or "none")
