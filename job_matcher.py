from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from skills_extractor import extract_skills


def match_resume(resume_text, job_description):

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform([
        resume_text,
        job_description
    ])

    similarity = cosine_similarity(vectors[0], vectors[1])[0][0]

    resume_skills = set(extract_skills(resume_text))
    job_skills = set(extract_skills(job_description))

    matched = resume_skills.intersection(job_skills)
    missing = job_skills - resume_skills

    if job_skills:
        skill_score = len(matched) / len(job_skills) * 100
    else:
        skill_score = 0

    return round(similarity * 100, 2), round(skill_score, 2), matched, missing