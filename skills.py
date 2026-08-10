def extract_skills(text):
    skills_db = [
        "python", "machine learning", "deep learning",
        "sql", "data analysis", "c++", "java", "html"
    ]

    found = []
    text = text.lower()

    for skill in skills_db:
        if skill in text:
            found.append(skill)

    return found