print("hello shreesh Kumar Yadav")
def generate_explanation(score, matched, missing):
    explanation = f"Candidate Score: {score}%\n\n"

    explanation += f"Matched Skills: {', '.join(matched)}\n"
    explanation += f"Missing Skills: {', '.join(missing)}\n\n"

    explanation += "Reason: "

    if score > 70:
        explanation += "Candidate is a strong fit."
    elif score > 40:
        explanation += "Candidate partially matches."
    else:
        explanation += "Candidate does not meet most requirements."

    return explanation