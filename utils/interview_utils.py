"""
interview_utils.py
Builds a mock interview question set (HR, behavioral, technical) tailored
to the target role/industry, with ideal-answer guidance for each question.
"""

import json
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")

with open(os.path.join(DATA_DIR, "interview_questions.json"), "r") as f:
    QUESTION_BANK = json.load(f)


def build_interview_set(industry: str, num_hr=2, num_behavioral=2, num_technical=3):
    hr = QUESTION_BANK["hr"][:num_hr]
    behavioral = QUESTION_BANK["behavioral"][:num_behavioral]

    technical = QUESTION_BANK.get("industry_specific", {}).get(industry, [])
    if not technical:
        technical = QUESTION_BANK["technical_generic"]
    technical = technical[:num_technical]

    return {
        "HR": hr,
        "Behavioral": behavioral,
        "Technical": technical,
    }


CONFIDENCE_TIPS = [
    "Pause for two seconds before answering -- it reads as thoughtful, not unsure.",
    "Use the STAR method (Situation, Task, Action, Result) to keep behavioral answers structured.",
    "Prepare one honest, framed sentence about your career break and then move the conversation forward.",
    "Bring two or three specific numbers or outcomes you can reference across different answers.",
    "Practice your opening 'tell me about yourself' out loud at least three times before the interview.",
]
