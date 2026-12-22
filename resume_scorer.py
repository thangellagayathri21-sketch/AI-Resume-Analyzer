def calculate_resume_score(text, skills):

    text = text.lower()

    score = 0
    breakdown = {}
    suggestions = []

    # Technical Skills
    skill_score = min(len(skills) * 3, 30)
    breakdown["Technical Skills"] = skill_score
    score += skill_score

    if skill_score < 30:
        suggestions.append("Add more relevant technical skills.")

    # Education
    education = ["education", "b.tech", "degree", "university", "college"]

    if any(word in text for word in education):
        breakdown["Education"] = 20
    else:
        breakdown["Education"] = 0
        suggestions.append("Add your education details.")

    score += breakdown["Education"]

    # Projects
    if "project" in text or "projects" in text:
        breakdown["Projects"] = 20
    else:
        breakdown["Projects"] = 0
        suggestions.append("Add your academic or personal projects.")

    score += breakdown["Projects"]

    # Experience
    experience = ["experience", "internship", "work experience"]

    if any(word in text for word in experience):
        breakdown["Experience"] = 15
    else:
        breakdown["Experience"] = 0
        suggestions.append("Add relevant internship or experience details if available.")

    score += breakdown["Experience"]

    # Certifications
    if "certification" in text or "certifications" in text:
        breakdown["Certifications"] = 10
    else:
        breakdown["Certifications"] = 0
        suggestions.append("Include relevant certifications if you have them.")

    score += breakdown["Certifications"]

    # Contact Information
    if "@" in text and any(char.isdigit() for char in text):
        breakdown["Contact Information"] = 5
    else:
        breakdown["Contact Information"] = 0
        suggestions.append("Check whether your email and phone number are included.")

    score += breakdown["Contact Information"]

    return score, breakdown, suggestions