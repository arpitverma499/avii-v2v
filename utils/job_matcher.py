"""
job_matcher.py
Ranks job postings against a user's profile using a transparent weighted
scoring model (skill overlap, location fit, salary fit, gap-friendliness).
No external API required.
"""

import os
import pandas as pd

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")


def load_jobs() -> pd.DataFrame:
    df = pd.read_csv(os.path.join(DATA_DIR, "jobs.csv"))
    df["skills_list"] = df["skills_required"].apply(lambda s: [x.strip() for x in s.split("|")])
    return df


def _skill_overlap_score(user_skills_lower, job_skills):
    job_skills_lower = {s.lower() for s in job_skills}
    if not job_skills_lower:
        return 0.0, [], []
    matched = [s for s in job_skills if s.lower() in user_skills_lower]
    missing = [s for s in job_skills if s.lower() not in user_skills_lower]
    return len(matched) / len(job_skills_lower), matched, missing


def recommend_jobs(
    user_skills,
    preferred_location: str,
    desired_salary: float,
    gap_years: float,
    industry: str = None,
    top_n: int = 6,
):
    df = load_jobs()
    user_skills_lower = {s.lower() for s in user_skills}

    if industry:
        # Soft preference: keep matching-industry rows first, but don't fully exclude others
        df["industry_match"] = (df["industry"] == industry).astype(int)
    else:
        df["industry_match"] = 0

    results = []
    for _, row in df.iterrows():
        overlap, matched, missing = _skill_overlap_score(user_skills_lower, row["skills_list"])

        location_score = 1.0 if (
            preferred_location.strip().lower() in ["remote", "any", ""]
            or row["location"].lower() == preferred_location.strip().lower()
            or row["remote"].lower() == "remote"
        ) else 0.4

        if desired_salary and desired_salary > 0:
            salary_mid = (row["salary_min"] + row["salary_max"]) / 2
            salary_diff = abs(salary_mid - desired_salary) / max(salary_mid, 1)
            salary_score = max(0.0, 1 - salary_diff)
        else:
            salary_score = 0.75

        gap_bonus = 0.08 if (row["gap_friendly"] == "Yes" and gap_years >= 0.5) else 0
        industry_bonus = 0.07 if row["industry_match"] == 1 else 0

        final_score = (
            overlap * 0.55
            + location_score * 0.18
            + salary_score * 0.12
            + gap_bonus
            + industry_bonus
        )
        final_score = min(final_score, 1.0)

        why = []
        if overlap > 0:
            why.append(f"Matches {len(matched)} of {len(row['skills_list'])} required skills")
        if row["gap_friendly"] == "Yes":
            why.append("Employer explicitly welcomes career-break returners")
        if industry_bonus:
            why.append("Aligned with your target industry")
        if location_score == 1.0:
            why.append("Fits your location or remote preference")
        if not why:
            why.append("Adjacent role worth exploring to broaden your options")

        results.append({
            "title": row["title"],
            "industry": row["industry"],
            "location": row["location"],
            "remote": row["remote"],
            "salary_min": row["salary_min"],
            "salary_max": row["salary_max"],
            "gap_friendly": row["gap_friendly"],
            "description": row["description"],
            "match_percent": round(final_score * 100),
            "matched_skills": matched,
            "missing_skills": missing,
            "why_recommended": why,
        })

    results.sort(key=lambda r: r["match_percent"], reverse=True)
    return results[:top_n]
