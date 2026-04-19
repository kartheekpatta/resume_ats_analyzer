from src.model_loader import load_model
from sentence_transformers import util

model = load_model()



IMPORTANT_SKILLS = [
    "python", "machine learning", "deep learning",
    "tensorflow", "pytorch", "rag", "llm", "langchain"
]


def get_weight(skill):
    return 2 if skill in IMPORTANT_SKILLS else 1


def match_skills(resume_skills, job_skills, job_text):
    matched = []
    missing = []

    # 🔹 Encode once
    resume_embeddings = model.encode(resume_skills)
    job_embeddings = model.encode(job_skills)

    for i, job_skill in enumerate(job_skills):
        found = False

        for j, res_skill in enumerate(resume_skills):
            score = util.cos_sim(
                resume_embeddings[j],
                job_embeddings[i]
            )

            if score > 0.7:
                matched.append(job_skill)
                found = True
                break

        if not found:
            missing.append(job_skill)

    # 🔹 Weighted score
    score = sum(get_weight(skill) for skill in matched)
    total = sum(get_weight(skill) for skill in job_skills)

    match_percent = (score / total) * 100 if total else 0

    return {
        "matched": matched,
        "missing": missing,
        "score": round(match_percent, 2)
    }