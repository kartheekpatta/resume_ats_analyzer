def calculate_ats(skill_score, semantic_score, missing_count=0):
    """
    Improved ATS scoring:
    - Balanced weighting
    - Penalizes missing critical skills
    """

    # 🔹 Dynamic weighting
    if skill_score < 50:
        skill_weight = 0.6
        semantic_weight = 0.4
    else:
        skill_weight = 0.5
        semantic_weight = 0.5

    base_score = (skill_weight * skill_score) + (semantic_weight * semantic_score)

    # 🔻 Penalty for missing skills
    penalty = min(missing_count * 1.5, 15)  # cap penalty

    final_score = base_score - penalty

    return round(max(final_score, 0), 2)


def get_score_breakdown(skill_score, semantic_score, missing_count):
    return {
        "skill_score": skill_score,
        "semantic_score": semantic_score,
        "missing_skills": missing_count,
        "note": "Score uses dynamic weighting + penalty for missing skills"
    }