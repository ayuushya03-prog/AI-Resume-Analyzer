import streamlit as st
from PIL import Image
import pytesseract
import spacy
from collections import Counter
import PyPDF2

# 🔥 Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# NLP model
nlp = spacy.load("en_core_web_sm")

# Custom modules
from skills import extract_skills
from matcher import match_skills
from explain import generate_explanation
from authenticator import detect_fake_skills

# UI Title
st.title("Glass-Box AI Recruiter")

# ---------------- TEXT ANALYSIS ---------------- #
resume = st.text_area("Paste Resume")
job = st.text_area("Paste Job Description")

if st.button("Analyze"):
    candidate_skills = extract_skills(resume)
    job_skills = extract_skills(job)

    score, matched, missing = match_skills(candidate_skills, job_skills)
    explanation = generate_explanation(score, matched, missing)

    auth_score, reasons = detect_fake_skills(resume, candidate_skills)

    st.write("Score:", score)
    st.write("Matched Skills:", matched)
    st.write("Missing Skills:", missing)
    st.write("Explanation:", explanation)

    st.subheader("Resume Authenticity Check")

    st.progress(auth_score)
    st.success(f"Authenticity Score: {auth_score}%")

    if auth_score < 50:
        st.error("Resume seems suspicious")

    st.markdown("Issues Found")
    for r in reasons:
        st.write("- ", r)

# ---------------- FILE UPLOAD SECTION ---------------- #
menu = ["Home", "Check Resume"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Check Resume":
    st.subheader("Resume Authenticity Check")

    uploaded_file = st.file_uploader(
        "Upload your document (Photo/PDF)", 
        type=["jpg", "jpeg", "png", "pdf"]
    )

    if uploaded_file is not None:

        # 🖼️ Image
        if uploaded_file.type.startswith("image"):
            image = Image.open(uploaded_file)
            st.image(image)
            text = pytesseract.image_to_string(image)

        # 📄 PDF
        else:
            reader = PyPDF2.PdfReader(uploaded_file)
            text = ""
            for page in reader.pages:
                text += page.extract_text()

        st.subheader("Extracted Text")
        st.write(text)

        # ---------------- NLP FAKE DETECTION ---------------- #
        doc = nlp(text)
        tokens = [token.text.lower() for token in doc if not token.is_stop]

        buzzwords = ["hardworking", "team player", "dynamic"]
        found_buzz = [w for w in buzzwords if w in text.lower()]

        skills = ["python", "ai", "machine learning"]
        fake_skills = []

        for skill in skills:
            if skill in text.lower():
                if "project" not in text.lower():
                    fake_skills.append(skill)

        word_counts = Counter(tokens)
        repeated_words = [w for w, c in word_counts.items() if c > 10]

        score = 100
        score -= len(found_buzz) * 5
        score -= len(fake_skills) * 10
        score -= len(repeated_words) * 2

        st.subheader(f"Authenticity Score: {score}/100")

        if score > 80:
            st.success("Resume looks genuine ")
        elif score > 50:
            st.warning("Some suspicious content ")
        else:
            st.error("Fake resume detected ")

        if found_buzz:
            st.warning(f"Buzzwords: {found_buzz}")

        if fake_skills:
            st.error(f"Fake skills: {fake_skills}")
import spacy
nlp = spacy.load("en_core_web_sm")
print("SpaCy working ")
