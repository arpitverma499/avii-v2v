# ReBloom --  Career Comeback Platform


 **Live Demo:** https://avii-rebloom-1.streamlit.app/

...
ReBloom helps women return to work with confidence after a career break due to
maternity, caregiving, or other personal reasons. It goes beyond job listings:
it assesses employability, closes the right skill gaps, strengthens the
resume, rehearses interviews, and matches roles that genuinely fit the
comeback -- all in one calm, premium-feeling product.

## Why ReBloom

Career breaks are common and valid, but re-entry is hard: skills feel stale,
resumes have gaps, interviews raise awkward questions, and job boards aren't
built for returners. ReBloom turns that uncertainty into a structured,
five-step plan.

## Features

1. **Career Gap Analysis** -- Enter your background and target role to get a
   Career Readiness Score, strengths, outdated skills, and prioritized skill
   gaps.
2. **Personalized Learning Roadmap** -- A staged, week-by-week plan (Foundation
   -> Momentum -> Job-Ready -> Certify & Showcase) built from your actual
   skill gaps, with free resources, certifications, and practice projects.
3. **Resume Improvement** -- Upload or paste a resume to get an ATS-style
   score, detected weaknesses, stronger bullet point rewrites, and a
   downloadable improved draft.
4. **AI Mock Interview** -- HR, behavioral, and technical questions tailored
   to your target industry, each with guidance on how to structure a strong
   answer, plus general confidence tips.
5. **Smart Job Recommendations** -- Ranked job matches based on skill overlap,
   location, salary fit, and whether the employer is known to welcome
   career-break returners, with a transparent "why recommended" breakdown.

A unified **Dashboard** ties it all together: readiness score, resume score,
skill gap count, top matches, and progress over time.

## Tech Stack

- Python, Streamlit (multi-page app)
- Pandas / NumPy for data handling
- Plotly for charts and gauges
- Scikit-learn-ready scoring pipeline (rule-based scoring used for full
  offline reliability during judging; swappable for embeddings/LLM calls)
- SQLite for persisting profile snapshots and progress history
- pypdf for resume text extraction

All AI-style features (scoring, gap detection, resume feedback, interview
question selection, job ranking) run on transparent, rule-based logic tuned
against realistic skill and job datasets -- so the app is fully functional
without any external API key, and every output is real and specific rather
than a placeholder.

## Project Structure

```
ReBloom/
  app.py                        # Entry point: landing + dashboard
  pages/
    1_Career_Gap_Analysis.py
    2_Learning_Roadmap.py
    3_Resume_Improvement.py
    4_Mock_Interview.py
    5_Job_Recommendations.py
  utils/
    styling.py                  # Theme, CSS, light/dark mode, UI helpers
    analysis.py                 # Gap analysis + confidence scoring engine
    roadmap.py                  # Learning roadmap builder
    resume_utils.py             # Resume parsing, scoring, rewrites
    interview_utils.py          # Interview question selection
    job_matcher.py               # Job ranking engine
    database.py                  # SQLite persistence
  data/
    skills_db.json               # Industry skill taxonomies
    jobs.csv                      # Sample job postings
    courses.json                  # Learning resources per skill
    interview_questions.json      # Interview question bank
  database/                      # SQLite file created at runtime
  requirements.txt
  README.md
```

## Running Locally

```bash
cd ReBloom
pip install -r requirements.txt
streamlit run app.py
```

Then open the local URL Streamlit prints (typically `http://localhost:8501`).

## Suggested Demo Flow (for judges)

1. Open the app -- note the calm, premium landing/dashboard experience.
2. Run **Career Gap Analysis** with a sample profile (e.g. Marketing Manager,
   3 years experience, 2-year maternity break, target role: Content
   Marketing Manager).
3. Show the **Learning Roadmap** it generates automatically from the
   detected skill gaps.
4. Paste a short resume into **Resume Improvement** to show scoring and
   bullet point rewrites.
5. Generate a **Mock Interview** set tailored to the target industry.
6. Show **Job Recommendations** ranked with a transparent match breakdown.
7. Return to the **Dashboard** to show everything tied together, including
   the progress-over-time chart.

## Notes on Extensibility

The codebase is intentionally modular so that any rule-based function
(`utils/analysis.py`, `utils/resume_utils.py`, `utils/interview_utils.py`,
`utils/job_matcher.py`) can be swapped for a real LLM/embedding call (OpenAI,
Gemini, Sentence Transformers) by replacing the function body while keeping
the same input/output contract used by the Streamlit pages.
