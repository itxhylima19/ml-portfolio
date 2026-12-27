"""Compares a CV with a job description."""
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = ["python", "java", "c++", "sql", "javascript", "html", "css", "machine learning",
          "deep learning", "data analysis", "pandas", "numpy", "scikit-learn", "pytorch",
          "tensorflow", "nlp", "excel", "power bi", "git", "docker", "aws", "streamlit", "selenium"]


def find_skills(text):
    """Skills from the list that appear as whole words in the text."""
    text = text.lower()
    # (?<!\w) and (?!\w) stop 'java' from matching inside 'javascript'
    return {s for s in SKILLS if re.search(rf"(?<!\w){re.escape(s)}(?!\w)", text)}


def similarity(cv, job):
    """TF-IDF turns each text into numbers; cosine similarity compares them (0 to 1)."""
    vectors = TfidfVectorizer(stop_words="english").fit_transform([cv, job])
    return float(cosine_similarity(vectors[0], vectors[1])[0, 0])


def analyse(cv, job):
    have, need = find_skills(cv), find_skills(job)
    return {
        "text_similarity": similarity(cv, job),
        "skill_match": len(have & need) / len(need) if need else 0.0,
        "matched": sorted(have & need),
        "missing": sorted(need - have),
    }
