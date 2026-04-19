import os
import streamlit as st

from src.extractor import extract_text_from_pdf
from src.preprocessing import preprocess
from src.skill_extractor import extract_skills
from src.matcher import match_skills
from src.similarity import compute_similarity
from src.ats_score import calculate_ats
from src.explain import generate_explanation

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(page_title="ATS Resume Analyzer", layout="wide")

st.title("🚀 ATS Resume Analyzer")
st.write("Analyze how well your resume matches a job description")

# -----------------------------
# Inputs
# -----------------------------
uploaded_file = st.file_uploader("📄 Upload Resume (PDF)", type=["pdf"])
job_description = st.text_area("📝 Paste Job Description", height=220)

# -----------------------------
# Main Logic
# -----------------------------
if uploaded_file is not None and job_description.strip():

    temp_path = "temp_resume.pdf"

    try:
        # Save uploaded file temporarily
        with open(temp_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        # Step 1: Extract text
        resume_text = extract_text_from_pdf(temp_path)

        if not resume_text or not resume_text.strip():
            st.error("⚠️ Could not extract text from the PDF. Try another file.")
        else:
            # Step 2: Preprocess
            clean_resume = preprocess(resume_text)
            clean_job = preprocess(job_description)

            # Step 3: Skill extraction
            resume_skills = extract_skills(clean_resume)
            job_skills = extract_skills(clean_job)

            # Step 4: Skill matching
            skill_result = match_skills(resume_skills, job_skills, clean_job)

            # Step 5: Semantic similarity
            similarity_score = compute_similarity(
            clean_resume,
            clean_job,
            resume_skills,
            job_skills
            )

            # Step 6: Final ATS score
            final_score = calculate_ats(
                skill_result["score"],
                similarity_score
            )

            # Step 7: Explanation
            explanation = generate_explanation(
                matched=skill_result["matched"],
                missing=skill_result["missing"],
                final_score=final_score,
                skill_score=skill_result["score"],
                semantic_score=similarity_score
            )

            # -----------------------------
            # UI OUTPUT
            # -----------------------------
            st.divider()

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("🎯 Skill Match", f"{skill_result['score']}%")

            with col2:
                st.metric("🧠 Semantic Match", f"{similarity_score}%")

            with col3:
                st.metric("🔥 ATS Score", f"{final_score}%")

            st.divider()

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("🟢 Matched Skills")
                if skill_result["matched"]:
                    for skill in skill_result["matched"]:
                        st.write(f"✔️ {skill}")
                else:
                    st.write("No matched skills found")

            with col2:
                st.subheader("🔴 Missing Skills")
                if skill_result["missing"]:
                    for skill in skill_result["missing"]:
                        st.write(f"❌ {skill}")
                else:
                    st.write("No missing skills")

            st.divider()

            st.subheader("📊 Detailed Analysis")
            st.write(explanation["summary"])
            st.write(explanation["score_breakdown"])

            st.subheader("🟢 Strengths")
            st.write(explanation["strengths"] if "strengths" in explanation else explanation.get("matched_analysis", ""))

            st.subheader("🔴 Gaps")
            st.write(explanation["gaps"] if "gaps" in explanation else explanation.get("missing_analysis", ""))

            st.subheader("💡 Suggestions")
            for suggestion in explanation["suggestions"]:
                st.write(f"- {suggestion}")

            st.subheader("🧠 Final Insight")
            st.write(explanation["insight"])

    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

elif uploaded_file is not None and not job_description.strip():
    st.info("Please paste a job description to analyze the resume.")

# -----------------------------
# Footer
# -----------------------------
st.divider()
st.caption("Built with ❤️ using NLP + ML")