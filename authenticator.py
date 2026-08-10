def detect_fake_skills(resume_text, skills):
    fake_score = 0
    reasons = []

    # Rule 1: Too many skills → suspicious
    if len(skills) > 15:
        fake_score += 30
        reasons.append("Too many skills listed")

    # Rule 2: No experience mentioned
    if "experience" not in resume_text.lower():
        fake_score += 20
        reasons.append("No experience mentioned")

    # Rule 3: Advanced skills but no proof
    advanced_skills = ["AI", "Machine Learning", "Deep Learning", "Blockchain"]
    for skill in advanced_skills:
        if skill.lower() in resume_text.lower():
            if "project" not in resume_text.lower():
                fake_score += 20
                reasons.append(f"{skill} mentioned without projects")

    # Rule 4: Repeated keywords (keyword stuffing)
    words = resume_text.lower().split()
    if len(words) != len(set(words)):
        fake_score += 10
        reasons.append("Repeated keywords detected")

    # Final authenticity
    authenticity = max(0, 100 - fake_score)

    return authenticity, reasons