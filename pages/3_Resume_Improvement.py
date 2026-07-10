import streamlit as st

from utils.styling import inject_global_css, hero, pill, section_label, theme_toggle
from utils.resume_utils import extract_text_from_upload, analyze_resume, generate_improved_resume_text
from utils.database import save_profile_snapshot

st.set_page_config(page_title="Resume Improvement | ReBloom", layout="wide")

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
    "Resume Improvement",
    "Upload your resume to get an ATS-friendly score, concrete weaknesses, and stronger "
    "bullet point rewrites tailored to your target role.",
    badge="Step 3 of 5",
)

result = st.session_state.get("gap_analysis_result")
target_role = result["desired_role"] if result else st.text_input("Target role (optional)", "")
target_skills = result["target_required_skills"] if result else []

if not result:
    st.info(
        "You can still analyze a resume without running the Gap Analysis first, "
        "but keyword matching will be more accurate once you have a target role set."
    )

uploaded_file = st.file_uploader("Upload your resume (PDF or TXT)", type=["pdf", "txt"])
pasted_text = st.text_area("...or paste your resume text here instead", height=180)

analyze_clicked = st.button("Analyze Resume", use_container_width=True)

if analyze_clicked:
    text = ""
    if uploaded_file is not None:
        text = extract_text_from_upload(uploaded_file)
    if not text and pasted_text.strip():
        text = pasted_text

    if not text.strip():
        st.warning("Please upload a resume file or paste your resume text before analyzing.")
    else:
        analysis = analyze_resume(text, target_role or "your target role", target_skills)
        st.session_state["resume_analysis"] = analysis
        st.session_state["resume_raw_text"] = text

        if result:
            save_profile_snapshot(
                name=st.session_state.get("user_name", ""),
                previous_role=result["previous_role"],
                industry=result["industry"],
                desired_role=result["desired_role"],
                confidence_score=result["confidence_score"],
                resume_score=analysis["resume_score"],
                data=result,
            )
        st.rerun()

analysis = st.session_state.get("resume_analysis")

if analysis:
    st.write("")
    section_label("Results")

    top1, top2 = st.columns([1, 2])
    with top1:
        st.markdown(
            f"""
            <div class="rb-card">
                <h3>Resume Score</h3>
                <div style="font-size:2.6rem; font-weight:800; color:#6E5AE0;">{analysis['resume_score']}<span style="font-size:1.2rem;color:#5B6472;">/100</span></div>
                <p>{analysis['word_count']} words analyzed</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with top2:
        matched_html = "".join(pill(s, "success") for s in analysis["matched_keywords"]) or "<em>No target keywords matched yet.</em>"
        missing_html = "".join(pill(s, "danger") for s in analysis["missing_keywords"][:10])
        st.markdown(
            f"""
            <div class="rb-card">
                <h4>Keyword Match for {target_role or 'your target role'}</h4>
                <p><strong>Found:</strong></p>{matched_html}
                <p style="margin-top:0.8rem;"><strong>Consider adding:</strong></p>{missing_html}
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("#### Weaknesses Detected")
    weak_html = "".join(f"<div class='rb-card-flat'>{w}</div>" for w in analysis["weaknesses"])
    st.markdown(weak_html, unsafe_allow_html=True)

    st.markdown("#### Suggested Bullet Point Rewrites")
    for r in analysis["rewrites"]:
        st.markdown(
            f"""
            <div class="rb-card">
                <p><strong>Original:</strong> {r['original']}</p>
                <p><strong>Improved:</strong> {r['improved']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    improved_text = generate_improved_resume_text(
        st.session_state.get("resume_raw_text", ""), analysis, target_role or "your target role"
    )
    st.download_button(
        "Download Improved Resume Draft (.txt)",
        data=improved_text,
        file_name="ReBloom_Improved_Resume.txt",
        mime="text/plain",
        use_container_width=True,
    )

    st.write("")
    st.page_link("pages/4_Mock_Interview.py", label="Continue to Mock Interview")
