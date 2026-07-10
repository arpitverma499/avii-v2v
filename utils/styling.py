"""
styling.py
Centralized visual theme for ReBloom.
Provides CSS injection for a premium, calm, career-oriented aesthetic
inspired by minimal SaaS product design (soft neutrals, rounded cards,
generous whitespace, restrained accent color).
"""

import streamlit as st


PALETTE = {
    "light": {
        "bg": "#F7F5F2",
        "bg_secondary": "#FFFFFF",
        "card": "#FFFFFF",
        "card_border": "rgba(17, 24, 39, 0.08)",
        "text_primary": "#1F2430",
        "text_secondary": "#5B6472",
        "accent": "#6E5AE0",
        "accent_soft": "#EDE9FB",
        "accent_gradient": "linear-gradient(135deg, #6E5AE0 0%, #9B7BEB 50%, #E8B4D9 100%)",
        "success": "#2F9E6B",
        "warning": "#C98A2C",
        "danger": "#D0563F",
        "shadow": "0 8px 30px rgba(31, 36, 48, 0.06)",
    },
    "dark": {
        "bg": "#14151B",
        "bg_secondary": "#1B1D26",
        "card": "#1F2129",
        "card_border": "rgba(255, 255, 255, 0.07)",
        "text_primary": "#EDEDF2",
        "text_secondary": "#A2A6B4",
        "accent": "#9B8CF2",
        "accent_soft": "#2A2740",
        "accent_gradient": "linear-gradient(135deg, #6E5AE0 0%, #9B7BEB 50%, #E8B4D9 100%)",
        "success": "#4FC48A",
        "warning": "#E0A94E",
        "danger": "#E27860",
        "shadow": "0 8px 30px rgba(0, 0, 0, 0.35)",
    },
}


def get_theme():
    mode = st.session_state.get("theme_mode", "light")
    return PALETTE[mode], mode


def inject_global_css():
    theme, mode = get_theme()

    css = f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Inter:wght@400;500;600&display=swap');

        html, body, [class*="css"] {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        }}

        h1, h2, h3, h4, h5, .rb-heading {{
            font-family: 'Manrope', sans-serif;
            letter-spacing: -0.02em;
        }}

        .stApp {{
            background: {theme['bg']};
            color: {theme['text_primary']};
        }}

       section[data-testid="stSidebar"] {{
    background: {theme['bg_secondary']};
    border-right: 1px solid {theme['card_border']};
}}

/* Everything inside sidebar */
section[data-testid="stSidebar"] {{
    background: {theme['bg_secondary']};
    border-right: 1px solid {theme['card_border']};
}}

/* Everything inside sidebar */
section[data-testid="stSidebar"] * {{
    color: {theme['text_primary']} !important;
}}

/* Navigation menu */
[data-testid="stSidebarNav"] {{
    background: transparent !important;
}}

[data-testid="stSidebarNav"] a {{
    color: {theme['text_primary']} !important;
    border-radius: 10px;
}}

[data-testid="stSidebarNav"] a:hover {{
    background: {theme['accent_soft']} !important;
}}

/* Active page */
[data-testid="stSidebarNav"] a[aria-current="page"] {{
    background: {theme['accent_soft']} !important;
}}

[data-testid="stSidebarNav"] a[aria-current="page"] * {{
    color: {theme['accent']} !important;
    font-weight: 700;
}}

/* Icons */
[data-testid="stSidebarNav"] svg {{
    fill: {theme['text_primary']} !important;
}}

        #MainMenu, footer  {{ visibility: hidden; }}

.block-container {{
    padding-top: 3rem;
    padding-bottom: 3rem;
    padding-left: 2rem;
    padding-right: 2rem;
    max-width: 100% !important;
}}

        /* ---------- Hero ---------- */
        

        /* ---------- Hero ---------- */
        .rb-hero {{
            background: {theme['accent_gradient']};
            border-radius: 28px;
            padding: 2.6rem 2.8rem;
            color: #FFFFFF;
            box-shadow: {theme['shadow']};
            margin-bottom: 1.8rem;
        }}
        .rb-hero h1 {{
            font-size: 2.1rem;
            font-weight: 800;
            margin-bottom: 0.4rem;
            color: #FFFFFF;
        }}
        .rb-hero p {{
            font-size: 1.02rem;
            opacity: 0.92;
            max-width: 640px;
            margin: 0;
        }}
        .rb-badge {{
            display: inline-block;
            background: rgba(255,255,255,0.18);
            padding: 0.28rem 0.8rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
            letter-spacing: 0.03em;
            text-transform: uppercase;
            margin-bottom: 0.9rem;
        }}

        /* ---------- Cards ---------- */
        .rb-card {{
            background: {theme['card']};
            border: 1px solid {theme['card_border']};
            border-radius: 20px;
            padding: 1.5rem 1.6rem;
            box-shadow: {theme['shadow']};
            margin-bottom: 1.1rem;
        }}
        .rb-card h3, .rb-card h4 {{
            margin-top: 0;
            color: {theme['text_primary']};
        }}
        .rb-card p {{
            color: {theme['text_secondary']};
        }}
        .rb-card-flat {{
            background: {theme['bg_secondary']};
            border: 1px solid {theme['card_border']};
            border-radius: 16px;
            padding: 1.1rem 1.3rem;
            margin-bottom: 0.8rem;
        }}

        .rb-metric {{
            background: {theme['card']};
            border: 1px solid {theme['card_border']};
            border-radius: 20px;
            padding: 1.2rem 1.3rem;
            text-align: left;
            box-shadow: {theme['shadow']};
        }}
        .rb-metric .value {{
            font-family: 'Manrope', sans-serif;
            font-size: 2rem;
            font-weight: 800;
            color: {theme['accent']};
            line-height: 1.1;
        }}
        .rb-metric .label {{
            color: {theme['text_secondary']};
            font-size: 0.85rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            margin-top: 0.3rem;
        }}

        /* ---------- Pills / tags ---------- */
        .rb-pill {{
            display: inline-block;
            padding: 0.28rem 0.75rem;
            border-radius: 999px;
            font-size: 0.8rem;
            font-weight: 600;
            margin: 0.15rem 0.3rem 0.15rem 0;
        }}
        .rb-pill-accent {{ background: {theme['accent_soft']}; color: {theme['accent']}; }}
        .rb-pill-success {{ background: rgba(47,158,107,0.12); color: {theme['success']}; }}
        .rb-pill-warning {{ background: rgba(201,138,44,0.14); color: {theme['warning']}; }}
        .rb-pill-danger {{ background: rgba(208,86,63,0.12); color: {theme['danger']}; }}

        /* ---------- Section labels ---------- */
        .rb-section-label {{
            font-size: 0.8rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: {theme['accent']};
            margin-bottom: 0.3rem;
        }}

        /* ---------- Timeline (roadmap) ---------- */
        .rb-timeline {{
            border-left: 3px solid {theme['accent_soft']};
            padding-left: 1.4rem;
            margin-left: 0.4rem;
        }}
        .rb-timeline-item {{
            position: relative;
            margin-bottom: 1.6rem;
        }}
        .rb-timeline-item::before {{
            content: '';
            position: absolute;
            left: -1.87rem;
            top: 0.15rem;
            width: 14px;
            height: 14px;
            border-radius: 50%;
            background: {theme['accent']};
            border: 3px solid {theme['bg']};
        }}

        /* ---------- Buttons ---------- */
        .stButton > button {{
            background: {theme['accent']};
            color: #FFFFFF;
            border: none;
            border-radius: 12px;
            padding: 0.55rem 1.3rem;
            font-weight: 600;
            transition: all 0.15s ease;
        }}
        .stButton > button:hover {{
            filter: brightness(1.08);
            transform: translateY(-1px);
        }}

        .stDownloadButton > button {{
            background: {theme['bg_secondary']};
            color: {theme['accent']};
            border: 1.5px solid {theme['accent']};
            border-radius: 12px;
            font-weight: 600;
        }}

        /* ---------- Inputs ---------- */
        .stTextInput input, .stNumberInput input, .stTextArea textarea,
        .stSelectbox div[data-baseweb="select"] > div {{
            border-radius: 12px !important;
            border: 1px solid {theme['card_border']} !important;
            background: {theme['bg_secondary']} !important;
            color: {theme['text_primary']} !important;
        }}

        .stProgress > div > div > div > div {{
            background-image: {theme['accent_gradient']};
        }}

        /* ---------- Sidebar nav look ---------- */
        .rb-sidebar-brand {{
            font-family: 'Manrope', sans-serif;
            font-weight: 800;
            font-size: 1.35rem;
            color: {theme['text_primary']};
            margin-bottom: 0.1rem;
        }}
        .rb-sidebar-tag {{
            color: {theme['text_secondary']};
            font-size: 0.82rem;
            margin-bottom: 1.4rem;
        }}

        hr {{ border-color: {theme['card_border']}; }}

        ::-webkit-scrollbar {{ width: 8px; }}
        ::-webkit-scrollbar-thumb {{ background: {theme['card_border']}; border-radius: 8px; }}
    /* ---------- Form Labels ---------- */

/* ---------- Form Labels ---------- */

[data-testid="stWidgetLabel"] {{
    color: {theme['text_primary']} !important;
}}

[data-testid="stWidgetLabel"] p {{
    color: {theme['text_primary']} !important;
}}

/* ---------- Markdown text & links ---------- */

.stMarkdown,
.stMarkdown p,
.stMarkdown span,
.stMarkdown li {{
    color: {theme['text_primary']} !important;
}}

.stMarkdown a {{
    color: {theme['accent']} !important;
    text-decoration: none;
}}

.stMarkdown a:hover {{
    text-decoration: underline;
}}

/* ---------- Sidebar collapse button ---------- */

[data-testid="collapsedControl"] {{
    color: {theme['text_primary']} !important;
    background: transparent !important;
}}

[data-testid="collapsedControl"] svg {{
    fill: {theme['text_primary']} !important;
}}
/* ---------- Streamlit Background ---------- */

.stApp,
[data-testid="stAppViewContainer"] {{
    background: {theme['bg']} !important;
}}

header[data-testid="stHeader"] {{
    background: {theme['bg']} !important;
    border-bottom: none !important;
}}

[data-testid="stToolbar"] {{
    background: transparent !important;
}}

[data-testid="stDecoration"] {{
    display: none;
}}
</style>
    """
    st.markdown(css, unsafe_allow_html=True)


def hero(title: str, subtitle: str, badge: str = "ReBloom"):
    st.markdown(
        f"""
        <div class="rb-hero">
            <div class="rb-badge">{badge}</div>
            <h1>{title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def metric_card(label: str, value: str):
    st.markdown(
        f"""
        <div class="rb-metric">
            <div class="value">{value}</div>
            <div class="label">{label}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def pill(text: str, kind: str = "accent"):
    return f'<span class="rb-pill rb-pill-{kind}">{text}</span>'


def section_label(text: str):
    st.markdown(f'<div class="rb-section-label">{text}</div>', unsafe_allow_html=True)


def theme_toggle():
    mode = st.session_state.get("theme_mode", "light")
    label = "Switch to dark mode" if mode == "light" else "Switch to light mode"
    if st.button(label, use_container_width=True, key="theme_toggle_btn"):
        st.session_state["theme_mode"] = "dark" if mode == "light" else "light"
        st.rerun()