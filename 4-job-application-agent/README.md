# Job Application Agent

A small multi-agent assistant that prepares job applications with a human in control.

1. Analyst (rule-based tool): scores the CV against the job and lists missing skills
2. Writer agent (LLM): drafts a cover letter from facts in the CV
3. Reviewer agent (LLM): rejects unsupported claims, and the writer revises (up to 3 rounds)
4. Human approval: the letter is saved only after you approve it

Built with Python, the Gemini API and Streamlit, without an agent framework.

## Run

`streamlit run app.py`

You need a Gemini API key from Google AI Studio. Set GEMINI_MODEL to change the model.
