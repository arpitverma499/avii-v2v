"""
ReBloom -- AI Career Comeback Platform
Main entry point: handles global setup, sidebar navigation, the landing
experience, and the personal dashboard.
"""

import streamlit as st
import plotly.graph_objects as go

from utils.styling import inject_global_css, hero, metric_card, pill, section_label, theme_toggle
from utils.database import init_db, get_latest_profile, get_history

st.set_page_config(
    page_title="ReBloom | AI Career Comeback Platform",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded",
)

if "theme_mode" not in st.session_state:
    st.session_state["theme_mode"] = "light"

inject_global_css()
init_db()

# ---------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------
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

# ---------------------------------------------------------------
# Hero
# ---------------------------------------------------------------
profile = st.session_state.get("gap_analysis_result")
user_name = st.session_state.get("user_name", "")

hero(
    title=f"Welcome back{', ' + user_name if user_name else ''}.",
    subtitle=(
        "ReBloom helps you re-enter the workforce with clarity: understand where you stand, "
        "close the right skill gaps, sharpen your resume, rehearse your interview, and find "
        "roles that genuinely fit your comeback."
    ),
)

# ---------------------------------------------------------------
# Dashboard content
# ---------------------------------------------------------------
if not profile:
    st.markdown("### Start your comeback plan")
    st.write(
        "You haven't run a Career Gap Analysis yet. That's the best place to start -- "
        "it powers your personalized roadmap, resume feedback, interview prep, and job matches."
    )
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(
            '<div class="rb-card"><h4>1. Gap Analysis</h4>'
            '<p>Tell us about your background and target role. Get a confidence score '
            'and a clear picture of your strengths and skill gaps.</p></div>',
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            '<div class="rb-card"><h4>2. Roadmap & Resume</h4>'
            '<p>Get a staged learning roadmap and a scored, improved version of your resume '
            'built around your target role.</p></div>',
            unsafe_allow_html=True,
        )
    with col3:
        st.markdown(
            '<div class="rb-card"><h4>3. Interview & Jobs</h4>'
            '<p>Practice with tailored mock interview questions, then explore job matches '
            'ranked for fit, not just keywords.</p></div>',
            unsafe_allow_html=True,
        )
    st.page_link("pages/1_Career_Gap_Analysis.py", label="Start Career Gap Analysis")

else:
    from utils.analysis import confidence_label

    resume_score = st.session_state.get("resume_analysis", {}).get("resume_score")
    roadmap = st.session_state.get("roadmap")
    jobs = st.session_state.get("job_matches", [])

    section_label("Your Snapshot")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric_card("Career Readiness", f"{profile['confidence_score']}/100")
    with c2:
        metric_card("Resume Score", f"{resume_score}/100" if resume_score is not None else "Not yet scored")
    with c3:
        metric_card("Skills Identified to Grow", str(len(profile["missing_skills"])))
    with c4:
        metric_card("Top Job Matches", str(len(jobs)) if jobs else "0")

    st.write("")
    left, right = st.columns([1.3, 1])

    with left:
        st.markdown("#### Readiness Breakdown")
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=profile["confidence_score"],
            number={"suffix": " / 100"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "#6E5AE0"},
                "steps": [
                    {"range": [0, 35], "color": "rgba(208,86,63,0.15)"},
                    {"range": [35, 55], "color": "rgba(201,138,44,0.15)"},
                    {"range": [55, 75], "color": "rgba(155,123,235,0.15)"},
                    {"range": [75, 100], "color": "rgba(47,158,107,0.15)"},
                ],
            },
        ))
        fig.update_layout(height=280, margin=dict(l=10, r=10, t=10, b=10),
                           paper_bgcolor="rgba(0,0,0,0)", font={"color": "inherit"})
        st.plotly_chart(fig, use_container_width=True)
        st.markdown(
            f"**Status:** {pill(confidence_label(profile['confidence_score']), 'accent')}",
            unsafe_allow_html=True,
        )

    with right:
        st.markdown("#### Strengths")
        for s in profile["strengths"][:4]:
            st.markdown(f"<div class='rb-card-flat'>{s}</div>", unsafe_allow_html=True)

    st.write("")
    st.markdown("#### Recommended Next Steps")
    n1, n2, n3 = st.columns(3)
    with n1:
        st.markdown(
            '<div class="rb-card"><h4>Build Your Roadmap</h4>'
            f'<p>{len(profile["missing_skills"])} skill gaps identified. '
            'Turn them into a week-by-week plan.</p></div>',
            unsafe_allow_html=True,
        )
        st.page_link("pages/2_Learning_Roadmap.py", label="View Roadmap")
    with n2:
        st.markdown(
            '<div class="rb-card"><h4>Improve Your Resume</h4>'
            '<p>Upload your resume to get an ATS-friendly score and stronger bullet points.</p></div>',
            unsafe_allow_html=True,
        )
        st.page_link("pages/3_Resume_Improvement.py", label="Improve Resume")
    with n3:
        st.markdown(
            '<div class="rb-card"><h4>Practice Interviewing</h4>'
            '<p>Rehearse HR, behavioral, and technical questions tailored to your target role.</p></div>',
            unsafe_allow_html=True,
        )
        st.page_link("pages/4_Mock_Interview.py", label="Start Mock Interview")

    history = get_history(limit=20)
    if len(history) > 1:
        st.write("")
        st.markdown("#### Progress Over Time")
        import pandas as pd
        hist_df = pd.DataFrame(history, columns=["timestamp", "confidence_score", "resume_score"])
        fig2 = go.Figure()
        fig2.add_trace(go.Scatter(y=hist_df["confidence_score"], mode="lines+markers",
                                   name="Career Readiness", line=dict(color="#6E5AE0", width=3)))
        fig2.add_trace(go.Scatter(y=hist_df["resume_score"], mode="lines+markers",
                                   name="Resume Score", line=dict(color="#E8B4D9", width=3)))
        fig2.update_layout(height=280, margin=dict(l=10, r=10, t=10, b=10),
                            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                            legend=dict(orientation="h", yanchor="bottom", y=1.02))
        st.plotly_chart(fig2, use_container_width=True)
