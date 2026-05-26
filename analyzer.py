import PyPDF2

skills_db = [
    "python",
    "sql",
    "machine learning",
    "excel",
    "java",
    "react",
    "flask",
    "tensorflow",
    "pandas",
    "numpy"
]

def extract_text_from_pdf(pdf_path):
    text = ""

    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)

        for page in reader.pages:
            text += page.extract_text()

    return text.lower()

def analyze_resume(text):
    found_skills = []

    for skill in skills_db:
        if skill in text:
            found_skills.append(skill)

    missing_skills = list(set(skills_db) - set(found_skills))

    score = int((len(found_skills) / len(skills_db)) * 100)

    return {
        "found_skills": found_skills,
        "missing_skills": missing_skills,
        "score": score
    }