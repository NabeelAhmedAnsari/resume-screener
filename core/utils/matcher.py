# core/utils/matcher.py
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def compute_ats_score(resume_text: str, job_text: str) -> float:
    """
    Compare resume text against a job description.
    Returns a score from 0.0 to 100.0.
    """
    if not resume_text or not job_text:
        return 0.0

    vectorizer = TfidfVectorizer(stop_words='english')
    matrix = vectorizer.fit_transform([resume_text, job_text])
    score = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]
    return round(score * 100, 2)