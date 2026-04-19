from data.skills import SKILLS


def extract_skills(text):
    """
    Extracts skills using strict word-boundary matching
    to avoid incorrect partial matches.
    """

    if not text:
        return []

    text = " " + text.lower() + " "
    found = set()

    for skill in SKILLS:
        skill_clean = " " + skill.lower() + " "
        if skill_clean in text:
            found.add(skill)

    return sorted(list(found))