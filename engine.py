from knowledge_base import PROJECTS


def recommend(interests, skills, months, level, limit=3):
    """Score every project against the student's facts and explain each score."""
    results = []
    for name, ints, need, min_months, lvl, steps in PROJECTS:
        same_i = [i for i in ints if i in interests]
        have = [s for s in need if s in skills]
        if min_months > months or not (same_i or have):
            continue
        score = 50 * bool(same_i) + round(40 * len(have) / len(need)) + (10 if lvl <= level else 0)
        why = []
        if same_i:
            why.append("Matches your interest in " + ", ".join(same_i))
        if have:
            why.append("You already know " + ", ".join(have))
        why.append(f"Fits your time (needs about {min_months} months)")
        if lvl > level:
            why.append("It is harder than the level you chose")
        results.append({"name": name, "score": score, "why": why, "steps": steps,
                        "learn": [s for s in need if s not in skills]})
    return sorted(results, key=lambda r: -r["score"])[:limit]
