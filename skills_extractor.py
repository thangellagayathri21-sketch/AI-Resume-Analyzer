import re

def extract_skills(text):

    skills = [
        "Python", "Java", "C", "C++", "C#",
        "SQL", "HTML", "CSS", "JavaScript",
        "React", "Node.js", "Machine Learning",
        "Deep Learning", "Artificial Intelligence",
        "Data Structures", "Algorithms",
        "DBMS", "Operating Systems",
        "Computer Networks", "NLP",
        "TensorFlow", "PyTorch",
        "Pandas", "NumPy", "Scikit-learn",
        "Flask", "Django", "Streamlit",
        "Git", "GitHub", "Excel"
    ]

    found_skills = []

    text = text.lower()

    for skill in skills:

        pattern = r'(?<![a-z0-9])' + re.escape(skill.lower()) + r'(?![a-z0-9])'

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills