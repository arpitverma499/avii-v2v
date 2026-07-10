import streamlit as st

from utils.styling import inject_global_css, hero, pill, section_label, theme_toggle
from utils.analysis import analyze_career_gap, get_industries, confidence_label, NEUTRAL_GAP_REASONS
from utils.database import save_profile_snapshot

st.set_page_config(page_title="Career Gap Analysis | ReBloom", layout="wide")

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
    "Career Gap Analysis",
    "Share your background and target role. ReBloom will assess your employability, "
    "surface strengths, and pinpoint exactly which skills to prioritize.",
    badge="Step 1 of 5",
)

industries = get_industries()
reason_options = [
    "Maternity / Parental Leave",
    "Caregiving Responsibilities",
    "Health & Recovery",
    "Further Education",
    "Relocation",
    "Layoff / Involuntary Break",
    "Personal / Other",
]

with st.form("gap_analysis_form"):
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Your name", value=st.session_state.get("user_name", ""))
        previous_role = st.text_input("Previous job role", placeholder="e.g. Marketing Manager")
        industry = st.selectbox("Industry", industries)
        years_experience = st.number_input("Years of experience before the break", min_value=0.0, max_value=45.0, step=0.5, value=3.0)
    with col2:
        gap_years = st.number_input("Career break duration (years)", min_value=0.0, max_value=30.0, step=0.5, value=2.0)
        gap_reason = st.selectbox("Reason for career break", reason_options)
        desired_role = st.text_input("Desired career / target role", placeholder="e.g. Business Analyst")

    existing_skills_raw = st.text_area(
        "Existing skills (comma separated)",
        placeholder="e.g. Excel, Team Leadership, Content Writing, SQL",
        height=90,
    )

    submitted = st.form_submit_button("Run Gap Analysis", use_container_width=True)

if submitted:
    if not previous_role or not desired_role:
        st.warning("Please fill in both your previous role and desired career to continue.")
    else:
        st.session_state["user_name"] = name
        result = analyze_career_gap(
            previous_role=previous_role,
            industry=industry,
            years_experience=years_experience,
            gap_years=gap_years,
            gap_reason=gap_reason,
            existing_skills_raw=existing_skills_raw,
            desired_role=desired_role,
        )
        result["previous_role"] = previous_role
        result["desired_role"] = desired_role
        result["gap_years"] = gap_years
        result["industry"] = industry

        st.session_state["gap_analysis_result"] = result
        st.session_state["target_industry"] = industry
        st.session_state["target_role"] = desired_role
        st.session_state["target_skills"] = result["target_required_skills"]

        save_profile_snapshot(
            name=name,
            previous_role=previous_role,
            industry=industry,
            desired_role=desired_role,
            confidence_score=result["confidence_score"],
            resume_score=st.session_state.get("resume_analysis", {}).get("resume_score", 0),
            data=result,
        )
        st.rerun()

result = st.session_state.get("gap_analysis_result")

if result:
    st.write("")
    section_label("Results")

    score = result["confidence_score"]
    label = confidence_label(score)

    top1, top2 = st.columns([1, 2])
    with top1:
        st.markdown(
            f"""
            <div class="rb-card">
                <h3>Career Readiness Score</h3>
                <div style="font-size:2.6rem; font-weight:800; color:#6E5AE0;">{score}<span style="font-size:1.2rem;color:#5B6472;">/100</span></div>
                {pill(label, 'accent')}
            </div>
            """,
            unsafe_allow_html=True,
        )
    with top2:
        st.markdown(
            f"""
            <div class="rb-card">
                <h4>Summary</h4>
                <p>Targeting <strong>{result['desired_role']}</strong> in <strong>{result['industry']}</strong>,
                coming from <strong>{result['previous_role']}</strong> with a
                {result['gap_years']:.1f}-year break. Based on your current skill set, ReBloom found
                {len(result['matched_skills'])} matching skills and {len(result['missing_skills'])} growth areas
                against what employers in this field typically expect.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("#### Strengths")
        strengths_html = "".join(f"<div class='rb-card-flat'>{s}</div>" for s in result["strengths"])
        st.markdown(strengths_html, unsafe_allow_html=True)

        if result["outdated_skills"]:
            st.markdown("#### Skills Worth Refreshing")
            pills_html = "".join(pill(s, "warning") for s in result["outdated_skills"])
            st.markdown(f"<div class='rb-card'>{pills_html}</div>", unsafe_allow_html=True)

    with c2:
        st.markdown("#### Skill Gaps to Close")
        pills_html = "".join(pill(s, "danger") for s in result["improvement_areas"])
        st.markdown(f"<div class='rb-card'>{pills_html}</div>", unsafe_allow_html=True)

        st.markdown("#### Skills You Already Have")
        matched_html = "".join(pill(s, "success") for s in result["matched_skills"]) or "<em>None matched yet -- your roadmap will build these from scratch.</em>"
        st.markdown(f"<div class='rb-card'>{matched_html}</div>", unsafe_allow_html=True)

    st.markdown("#### Recommended Certifications")
    cert_html = "".join(pill(c, "accent") for c in result["certifications"])
    st.markdown(f"<div class='rb-card'>{cert_html}</div>", unsafe_allow_html=True)

    st.write("")
    st.page_link("pages/2_Learning_Roadmap.py", label="Continue to Learning Roadmap")
