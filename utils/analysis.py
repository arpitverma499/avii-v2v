"""
analysis.py
Rule-based career gap analysis engine. Computes an employability confidence
score, detects outdated/missing skills, and surfaces strengths, without
requiring an external AI API (keeps the app fully functional offline).
"""

import json
import os
import re

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")

with open(os.path.join(DATA_DIR, "skills_db.json"), "r") as f:
    SKILLS_DB = json.load(f)

# Reasons that carry no employability penalty in a fair, modern hiring lens.
NEUTRAL_GAP_REASONS = {
    "maternity / parental leave",
    "caregiving responsibilities",
    "health & recovery",
    "further education",
    "relocation",
}


def normalize_skills(raw: str):
    """Split a comma/newline separated skills string into a clean list."""
    if not raw:
        return []
    parts = re.split(r"[,\n;]+", raw)
    return sorted({p.strip() for p in parts if p.strip()})


def get_industries():
    return list(SKILLS_DB.keys())


def _gap_penalty(gap_years: float, reason: str) -> float:
    """Return a 0-1 penalty multiplier based on gap length and reason.
    Longer gaps reduce the score modestly; socially valid reasons soften it.
    """
    base_penalty = min(gap_years * 2.5, 22)  # cap penalty contribution
    if reason.lower() in NEUTRAL_GAP_REASONS:
        base_penalty *= 0.5
    return base_penalty


def analyze_career_gap(
    previous_role: str,
    industry: str,
    years_experience: float,
    gap_years: float,
    gap_reason: str,
    existing_skills_raw: str,
    desired_role: str,
):
    """Run the full gap analysis and return a structured result dict."""

    profile = SKILLS_DB.get(industry, SKILLS_DB["Software Development"])
    user_skills = normalize_skills(existing_skills_raw)
    user_skills_lower = {s.lower() for s in user_skills}

    target_required = set(profile["core_skills"] + profile["trending_skills"])
    target_required_lower = {s.lower(): s for s in target_required}

    matched = [orig for low, orig in target_required_lower.items() if low in user_skills_lower]
    missing = [s for s in target_required if s.lower() not in user_skills_lower]

    outdated = [s for s in user_skills if s.lower() in {o.lower() for o in profile["outdated_skills"]}]

    # --- Scoring ---
    experience_score = min(years_experience * 6, 40)  # up to 40 pts
    skill_match_ratio = len(matched) / max(len(target_required), 1)
    skill_score = skill_match_ratio * 45  # up to 45 pts
    outdated_penalty = min(len(outdated) * 4, 15)
    gap_penalty = _gap_penalty(gap_years, gap_reason)

    raw_score = 15 + experience_score + skill_score - outdated_penalty - gap_penalty
    confidence_score = int(max(5, min(round(raw_score), 98)))

    # --- Strengths ---
    strengths = []
    if years_experience >= 3:
        strengths.append(f"{years_experience:.0f}+ years of prior hands-on experience in {previous_role}")
    if matched:
        strengths.append(f"Already strong in {', '.join(matched[:4])}")
    strengths.append("Demonstrated resilience and time-management from navigating a career break")
    if gap_reason.lower() in NEUTRAL_GAP_REASONS:
        strengths.append("Career break reason reflects planning and responsibility, not disengagement")

    # --- Improvement areas ---
    improvement_areas = missing[:6] if missing else ["Portfolio building to showcase existing expertise"]

    result = {
        "confidence_score": confidence_score,
        "matched_skills": matched,
        "missing_skills": missing,
        "outdated_skills": outdated,
        "strengths": strengths,
        "improvement_areas": improvement_areas,
        "certifications": profile.get("certifications", []),
        "soft_skills_to_highlight": profile.get("soft_skills", []),
        "target_required_skills": sorted(target_required),
        "user_skills": user_skills,
        "industry_profile": profile,
    }
    return result


def confidence_label(score: int) -> str:
    if score >= 75:
        return "Strong Match"
    if score >= 55:
        return "Good Foundation"
    if score >= 35:
        return "Building Momentum"
    return "Early Stage"
