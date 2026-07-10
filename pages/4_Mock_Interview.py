import streamlit as st

from utils.styling import inject_global_css, hero, section_label, theme_toggle
from utils.interview_utils import build_interview_set, CONFIDENCE_TIPS

st.set_page_config(page_title="Mock Interview | ReBloom", layout="wide")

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
    "AI Mock Interview",
    "Practice with a tailored mix of HR, behavioral, and technical questions, "
    "each with guidance on how to structure a strong answer.",
    badge="Step 4 of 5",
)

result = st.session_state.get("gap_analysis_result")
industry = result["industry"] if result else None

if not result:
    st.info("Run your Career Gap Analysis first so questions can be tailored to your target industry.")
    st.page_link("pages/1_Career_Gap_Analysis.py", label="Go to Career Gap Analysis")
else:
    if st.button("Generate My Interview Set", use_container_width=True) or "interview_set" not in st.session_state:
        st.session_state["interview_set"] = build_interview_set(industry)

    interview_set = st.session_state["interview_set"]

    tabs = st.tabs(["HR Questions", "Behavioral Questions", "Technical Questions", "Confidence Tips"])

    with tabs[0]:
        for i, item in enumerate(interview_set["HR"]):
            with st.expander(f"Q{i+1}. {item['q']}"):
                st.text_area("Draft your answer", key=f"hr_{i}", height=100)
                st.markdown(f"**Guidance:** {item['tip']}")

    with tabs[1]:
        for i, item in enumerate(interview_set["Behavioral"]):
            with st.expander(f"Q{i+1}. {item['q']}"):
                st.text_area("Draft your answer", key=f"beh_{i}", height=100)
                st.markdown(f"**Guidance:** {item['tip']}")

    with tabs[2]:
        for i, item in enumerate(interview_set["Technical"]):
            with st.expander(f"Q{i+1}. {item['q']}"):
                st.text_area("Draft your answer", key=f"tech_{i}", height=100)
                st.markdown(f"**Guidance:** {item['tip']}")

    with tabs[3]:
        section_label("Confidence Tips")
        tips_html = "".join(f"<div class='rb-card-flat'>{t}</div>" for t in CONFIDENCE_TIPS)
        st.markdown(tips_html, unsafe_allow_html=True)

    st.write("")
    st.page_link("pages/5_Job_Recommendations.py", label="Continue to Job Recommendations")
