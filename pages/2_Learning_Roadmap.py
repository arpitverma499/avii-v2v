import streamlit as st

from utils.styling import inject_global_css, hero, pill, section_label, theme_toggle
from utils.roadmap import build_roadmap

st.set_page_config(page_title="Learning Roadmap | ReBloom", layout="wide")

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
    "Personalized Learning Roadmap",
    "A staged plan that turns your skill gaps into a concrete week-by-week path, "
    "with free resources and certifications along the way.",
    badge="Step 2 of 5",
)

result = st.session_state.get("gap_analysis_result")

if not result:
    st.info("Run your Career Gap Analysis first so ReBloom can tailor a roadmap to your actual skill gaps.")
    st.page_link("pages/1_Career_Gap_Analysis.py", label="Go to Career Gap Analysis")
else:
    weeks_available = st.slider("How many weeks would you like to plan for?", min_value=4, max_value=24, value=12, step=2)

    roadmap = build_roadmap(result["improvement_areas"], result.get("certifications", []), weeks_available)
    st.session_state["roadmap"] = roadmap

    section_label(f"Roadmap toward {result['desired_role']}")
    st.markdown('<div class="rb-timeline">', unsafe_allow_html=True)
    for stage in roadmap:
        skill_names = ", ".join(s["skill"] for s in stage["skills"])
        st.markdown(
            f"""
            <div class="rb-timeline-item">
                <div class="rb-card">
                    <div class="rb-section-label">{stage['week_range']}</div>
                    <h4>{stage['stage']}: {skill_names}</h4>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        for block in stage["skills"]:
            with st.expander(f"Resources for: {block['skill']}"):
                for r in block["resources"]:
                    st.markdown(f"- {r}")
    st.markdown("</div>", unsafe_allow_html=True)

    st.write("")
    st.markdown("#### Suggested Practice Projects")
    projects = [
        f"Build a mini project applying {result['improvement_areas'][0]} to a real or sample dataset/task."
        if result["improvement_areas"] else "Assemble a portfolio piece showcasing your top existing skill.",
        f"Recreate a small case study relevant to {result['desired_role']} and document your process publicly.",
        "Volunteer or freelance on a short-term project to gain a fresh, recent reference point on your resume.",
    ]
    proj_html = "".join(f"<div class='rb-card-flat'>{p}</div>" for p in projects)
    st.markdown(proj_html, unsafe_allow_html=True)

    st.write("")
    st.page_link("pages/3_Resume_Improvement.py", label="Continue to Resume Improvement")
