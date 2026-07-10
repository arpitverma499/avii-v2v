"""
resume_utils.py
Extracts text from an uploaded resume (PDF or TXT/DOCX-as-text), scores it
against ATS-friendly heuristics, and generates concrete improvement
suggestions and stronger bullet point rewrites -- all rule-based so the
feature works fully without an external AI API.
"""

import io
import re

WEAK_VERBS = {
    "responsible for", "worked on", "helped with", "involved in",
    "handled", "did", "assisted", "was part of", "duties included",
}

STRONG_VERB_MAP = {
    "responsible for": "Led",
    "worked on": "Delivered",
    "helped with": "Contributed to",
    "involved in": "Drove",
    "handled": "Managed",
    "did": "Executed",
    "assisted": "Supported and accelerated",
    "was part of": "Collaborated on",
    "duties included": "Owned",
}

SECTION_KEYWORDS = {
    "contact": ["email", "phone", "linkedin", "@"],
    "summary": ["summary", "objective", "profile"],
    "experience": ["experience", "employment", "work history"],
    "education": ["education", "degree", "university", "college"],
    "skills": ["skills", "competencies", "proficiencies"],
}


def extract_text_from_upload(uploaded_file) -> str:
    """Extract raw text from an uploaded resume file (pdf or plain text)."""
    filename = uploaded_file.name.lower()
    raw_bytes = uploaded_file.read()

    if filename.endswith(".pdf"):
        try:
            from pypdf import PdfReader
            reader = PdfReader(io.BytesIO(raw_bytes))
            text = "\n".join(page.extract_text() or "" for page in reader.pages)
            return text
        except Exception:
            return ""
    else:
        # .txt or fallback: decode bytes directly
        try:
            return raw_bytes.decode("utf-8", errors="ignore")
        except Exception:
            return ""


def _detect_sections(text_lower: str):
    found = {}
    for section, keywords in SECTION_KEYWORDS.items():
        found[section] = any(kw in text_lower for kw in keywords)
    return found


def _count_quantified_bullets(lines):
    return sum(1 for line in lines if re.search(r"\d", line))


def analyze_resume(text: str, target_role: str, target_skills):
    text_lower = text.lower()
    lines = [l.strip("-*• \t") for l in text.split("\n") if l.strip()]

    word_count = len(text.split())
    sections = _detect_sections(text_lower)
    sections_found = sum(sections.values())

    quantified = _count_quantified_bullets(lines)
    quantified_ratio = quantified / max(len(lines), 1)

    weak_hits = [w for w in WEAK_VERBS if w in text_lower]

    matched_keywords = [s for s in target_skills if s.lower() in text_lower]
    missing_keywords = [s for s in target_skills if s.lower() not in text_lower]

    # --- Scoring model (0-100) ---
    score = 0
    score += min(sections_found / len(SECTION_KEYWORDS), 1) * 25          # structure: 25 pts
    score += min(word_count / 500, 1) * 15                                 # sufficient content: 15 pts
    score += min(quantified_ratio * 3, 1) * 20                             # quantified impact: 20 pts
    score += (1 - min(len(weak_hits) / 5, 1)) * 15                         # strong language: 15 pts
    score += (len(matched_keywords) / max(len(target_skills), 1)) * 25     # keyword/ATS match: 25 pts
    resume_score = int(round(min(score, 100)))

    weaknesses = []
    if sections_found < len(SECTION_KEYWORDS):
        missing_sections = [s for s, present in sections.items() if not present]
        weaknesses.append(f"Missing or unclear sections: {', '.join(missing_sections)}")
    if word_count < 250:
        weaknesses.append("Resume content is quite short; add more detail on responsibilities and achievements")
    if quantified_ratio < 0.2:
        weaknesses.append("Most bullet points lack measurable results (numbers, percentages, outcomes)")
    if weak_hits:
        weaknesses.append("Passive or weak phrasing detected (e.g. 'responsible for', 'helped with')")
    if missing_keywords:
        weaknesses.append(f"Missing keywords relevant to {target_role}: {', '.join(missing_keywords[:6])}")

    if not weaknesses:
        weaknesses.append("Resume is solid overall; focus on tailoring keywords per job application")

    # --- Suggested bullet rewrites ---
    rewrites = []
    for line in lines:
        line_lower = line.lower()
        for weak, strong in STRONG_VERB_MAP.items():
            if weak in line_lower and len(line) > 15:
                idx = line_lower.find(weak)
                rewritten = strong + line[idx + len(weak):]
                if not re.search(r"\d", rewritten):
                    rewritten += " -- add a measurable outcome (e.g. team size, % improvement, timeframe)"
                rewrites.append({"original": line, "improved": rewritten.strip()})
                break
        if len(rewrites) >= 5:
            break

    if not rewrites:
        rewrites.append({
            "original": "(No clearly weak bullet points detected)",
            "improved": "Consider adding one quantified achievement bullet per role, "
                        "e.g. 'Improved X by Y% through Z action.'",
        })

    return {
        "resume_score": resume_score,
        "word_count": word_count,
        "sections_found": sections,
        "weaknesses": weaknesses,
        "rewrites": rewrites,
        "matched_keywords": matched_keywords,
        "missing_keywords": missing_keywords,
    }


def generate_improved_resume_text(original_text: str, analysis: dict, target_role: str) -> str:
    """Produce a downloadable improved resume draft with suggestions applied
    as visible annotations, so the user can see exactly what changed.
    """
    header = (
        f"IMPROVED RESUME DRAFT -- Tailored for: {target_role}\n"
        f"Resume Score (before edits): {analysis['resume_score']}/100\n"
        + "=" * 60 + "\n\n"
    )

    keyword_block = ""
    if analysis["missing_keywords"]:
        keyword_block = (
            "SUGGESTED KEYWORDS TO ADD (for ATS matching):\n"
            + ", ".join(analysis["missing_keywords"][:10])
            + "\n\n" + "-" * 60 + "\n\n"
        )

    rewrite_block = "SUGGESTED BULLET POINT IMPROVEMENTS:\n\n"
    for r in analysis["rewrites"]:
        rewrite_block += f"- Original:  {r['original']}\n"
        rewrite_block += f"  Improved:  {r['improved']}\n\n"
    rewrite_block += "-" * 60 + "\n\n"

    footer = "ORIGINAL RESUME CONTENT:\n\n" + original_text

    return header + keyword_block + rewrite_block + footer
