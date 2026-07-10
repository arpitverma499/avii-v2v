"""
roadmap.py
Builds a personalized, staged learning roadmap from a list of missing
skills, using the local course dataset with a sensible fallback.
"""

import json
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")

with open(os.path.join(DATA_DIR, "courses.json"), "r") as f:
    COURSES = json.load(f)


def _resources_for(skill: str):
    return COURSES.get(skill, COURSES["default"])


def build_roadmap(missing_skills, certifications, weeks_available: int = 12):
    """Return a staged roadmap: beginner -> intermediate -> advanced,
    each stage populated with skills, resources, and a suggested project.
    """
    if not missing_skills:
        missing_skills = ["Portfolio Project Development"]

    # Distribute skills across stages: first third beginner-focus skills,
    # middle third intermediate, remainder advanced/polish.
    n = len(missing_skills)
    cut1 = max(1, round(n / 3))
    cut2 = max(cut1 + 1, round(2 * n / 3))

    beginner_skills = missing_skills[:cut1]
    intermediate_skills = missing_skills[cut1:cut2]
    advanced_skills = missing_skills[cut2:] or missing_skills[-1:]

    weeks_per_stage = max(2, weeks_available // 3)

    stages = []
    for stage_name, skills, week_start in [
        ("Foundation", beginner_skills, 1),
        ("Momentum", intermediate_skills, weeks_per_stage + 1),
        ("Job-Ready", advanced_skills, weeks_per_stage * 2 + 1),
    ]:
        level_key = {"Foundation": "beginner", "Momentum": "intermediate", "Job-Ready": "advanced"}[stage_name]
        skill_blocks = []
        for skill in skills:
            res = _resources_for(skill)
            skill_blocks.append({
                "skill": skill,
                "resources": res.get(level_key, res.get("beginner", [])),
            })
        stages.append({
            "stage": stage_name,
            "week_range": f"Week {week_start}-{week_start + weeks_per_stage - 1}",
            "skills": skill_blocks,
        })

    # Add a certification + practice project milestone at the end
    stages.append({
        "stage": "Certify & Showcase",
        "week_range": f"Week {weeks_available - 1}-{weeks_available}",
        "skills": [{
            "skill": "Portfolio & Credentials",
            "resources": (certifications[:2] if certifications else ["Industry-recognized certification of choice"])
                          + ["Build one capstone project demonstrating your top 3 new skills"],
        }],
    })

    return stages
