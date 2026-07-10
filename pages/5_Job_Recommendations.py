import streamlit as st

from utils.styling import inject_global_css, hero, pill, section_label, theme_toggle
from utils.job_matcher import recommend_jobs

st.set_page_config(page_title="Job Recommendations | ReBloom", layout="wide")

if "theme_mode" not in st.session_state:
    st.session_state["theme_mode"] = "light"
inject_global_css()

with st.sidebar:
    st.markdown('<div class="rb-sidebar-brand">ReBloom</div>', unsafe_allow_html=True)
    st.markdown('<div class="rb-sidebar-tag">Your career comeback, structured.</div>', unsafe_allow_html=True)
    st.divider()
    st.page_link("app.py", label="Dashboard")
    st.page_link("pages/1_Career_Gap_Analysis.py", label="Career Gap Analysis")
    st.page_link("pages/2_Learning_Roadmap.py", label="Learning Roadmap")
    st.page_link("pages/3_Resume_Improvement.py", label="Resume Improvement")
    st.page_link("pages/4_Mock_Interview.py", label="Mock Interview")
    st.page_link("pages/5_Job_Recommendations.py", label="Job Recommendations")
    st.divider()
    theme_toggle()

hero(
    "Smart Job Recommendations",
    "Roles ranked by genuine fit -- skills overlap, location, salary range, and "
    "whether the employer is known to welcome career-break returners.",
    badge="Step 5 of 5",
)

result = st.session_state.get("gap_analysis_result")

if not result:
    st.info("Run your Career Gap Analysis first so job matches reflect your real skill set.")
    st.page_link("pages/1_Career_Gap_Analysis.py", label="Go to Career Gap Analysis")
else:
    col1, col2, col3 = st.columns(3)
    with col1:
        preferred_location = st.text_input("Preferred location", value="Remote")
    with col2:
        desired_salary = st.number_input("Desired annual salary (optional)", min_value=0, value=0, step=5000)
    with col3:
        top_n = st.slider("Number of matches to show", min_value=3, max_value=10, value=6)

    if st.button("Find My Job Matches", use_container_width=True):
        jobs = recommend_jobs(
            user_skills=result["user_skills"],
            preferred_location=preferred_location,
            desired_salary=desired_salary,
            gap_years=result["gap_years"],
            industry=result["industry"],
            top_n=top_n,
        )
        st.session_state["job_matches"] = jobs
        st.rerun()

    jobs = st.session_state.get("job_matches", [])

    if jobs:
        section_label(f"{len(jobs)} Matches Found")
        for job in jobs:
            matched_html = "".join(pill(s, "success") for s in job["matched_skills"][:6])
            missing_html = "".join(pill(s, "danger") for s in job["missing_skills"][:6])
            why_html = "".join(f"<li>{w}</li>" for w in job["why_recommended"])
            gap_pill = pill("Career-Break Friendly", "accent") if job["gap_friendly"] == "Yes" else ""

            st.markdown(
                f"""
                <div class="rb-card">
                    <div style="display:flex; justify-content:space-between; align-items:flex-start;">
                        <div>
                            <h3 style="margin-bottom:0.1rem;">{job['title']}</h3>
                            <p style="margin-top:0;">{job['industry']} &middot; {job['location']} ({job['remote']})
                            &middot; {'{:,}'.format(job['salary_min'])}-{'{:,}'.format(job['salary_max'])}</p>
                        </div>
                        <div style="text-align:right;">
                            <div style="font-size:1.6rem; font-weight:800; color:#6E5AE0;">{job['match_percent']}%</div>
                            <div style="font-size:0.8rem; color:#5B6472;">Match Score</div>
                        </div>
                    </div>
                    <p>{job['description']}</p>
                    {gap_pill}
                    <p style="margin-top:0.8rem;"><strong>Why recommended:</strong></p>
                    <ul>{why_html}</ul>
                    <p><strong>Matched skills:</strong></p>{matched_html}
                    <p style="margin-top:0.6rem;"><strong>Skills to develop:</strong></p>{missing_html}
                </div>
                """,
                unsafe_allow_html=True,
            )
    else:
        st.write("Set your preferences above and click **Find My Job Matches** to see ranked recommendations.")
