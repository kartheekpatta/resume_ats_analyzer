def generate_explanation(matched, missing, final_score, skill_score, semantic_score):

    explanation = {}

    total_required = len(matched) + len(missing)

    # 🧾 SUMMARY
    explanation["summary"] = (
        f"Your resume scored {final_score}% for this role. "
        f"You matched {len(matched)} out of {total_required} required skills."
    )

    # 📊 BREAKDOWN
    explanation["score_breakdown"] = (
        f"This score combines:\n"
        f"• Skill Match: {skill_score}%\n"
        f"• Semantic Relevance: {semantic_score}%\n\n"
        f"It reflects both exact skill overlap and contextual alignment with the job description."
    )

    # 🟢 STRENGTHS
    if matched:
        explanation["strengths"] = (
            f"You have strong alignment in: {', '.join(matched[:8])}."
        )
    else:
        explanation["strengths"] = "No strong matching skills were identified."

    # 🔴 GAPS
    if missing:
        explanation["gaps"] = (
            f"Key missing areas include: {', '.join(missing[:8])}."
        )
    else:
        explanation["gaps"] = "You cover all major required skills."

    # 💡 SMART SUGGESTIONS
    suggestions = []

    if missing:
        suggestions.append(
            "Add missing skills to your resume if you have experience with them."
        )

    if skill_score < 60:
        suggestions.append(
            "Highlight core technical skills more clearly in your resume."
        )

    if semantic_score < 60:
        suggestions.append(
            "Use terminology closer to the job description (improves ATS matching)."
        )

    if final_score < 70:
        suggestions.append(
            "Tailor your resume specifically for this role instead of using a generic version."
        )

    suggestions.append(
        "Include measurable impact (e.g., 'improved accuracy by 20%')."
    )

    explanation["suggestions"] = suggestions

    # 🧠 FINAL INSIGHT
    if final_score >= 80:
        insight = "Excellent alignment. High chance of passing ATS screening."
    elif final_score >= 65:
        insight = "Good match. Minor improvements can boost your chances."
    elif final_score >= 50:
        insight = "Moderate match. Several key improvements needed."
    else:
        insight = "Low alignment. Resume needs significant improvement for this role."

    explanation["insight"] = insight

    return explanation