"""Run: streamlit run app.py"""
import csv
import datetime
import os

import streamlit as st

from agents import call_gemini, run_pipeline

st.title("Job Application Agent")
key = st.text_input("Gemini API key", value=os.environ.get("GEMINI_API_KEY", ""), type="password")
company = st.text_input("Company")
cv = st.text_area("Your CV text", height=180)
job = st.text_area("Job description", height=180)

if st.button("Run agents"):
    if not (key and cv.strip() and job.strip()):
        st.warning("Enter the API key, CV and job description.")
    else:
        try:
            with st.spinner("Agents are working..."):
                st.session_state["result"] = run_pipeline(cv, job, lambda p: call_gemini(p, key))
        except Exception as error:
            st.session_state.pop("result", None)
            st.error(f"API call failed: {error}")

result = st.session_state.get("result")
if result:
    st.metric("Skill match", f"{result['score']:.0%}")
    st.write("**Missing skills:**", ", ".join(result["missing"]) or "none")
    for line in result["log"]:
        st.caption(line)
    if result["letter"]:
        if not result["approved"]:
            st.warning("The reviewer did not approve this draft. Check it carefully.")
        letter = st.text_area("Cover letter (edit before using)", result["letter"], height=260)
        # Human in the loop: nothing is saved or sent without this click
        if st.button("I approve - save to tracker"):
            new_file = not os.path.exists("applications.csv")
            with open("applications.csv", "a", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                if new_file:
                    writer.writerow(["date", "company", "score", "cover_letter"])
                writer.writerow([datetime.date.today(), company, round(result["score"], 2), letter])
            st.success("Saved to applications.csv")
