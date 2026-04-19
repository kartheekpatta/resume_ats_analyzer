from sentence_transformers import SentenceTransformer, util
import streamlit as st


# ✅ Load model once
@st.cache_resource
def load_model():
    return SentenceTransformer("all-mpnet-base-v2")


model = load_model()


def compute_similarity(resume_text, job_text, resume_skills, job_skills):
    """
    Semantic similarity using embeddings + skill-enhanced text
    """

    if not resume_text or not job_text:
        return 0.0

    try:
        # 🔥 Combine skills with text
        combined_resume = resume_text + " " + " ".join(resume_skills)
        combined_job = job_text + " " + " ".join(job_skills)

        embeddings = model.encode([combined_resume, combined_job])

        score = util.cos_sim(embeddings[0], embeddings[1]).item()

        return round(score * 100, 2)

    except Exception as e:
        print(f"Error computing similarity: {e}")
        return 0.0