
import streamlit as st


# =========================================================
# MODELFLOW AI - CYBER PRISM DESIGN SYSTEM
# =========================================================

PAGES = [
    "Overview",
    "Dataset Studio",
    "Training Lab",
    "Model Evaluation",
    "Model Registry",
    "Deployment Hub",
    "Model Insights",
    "Live Monitoring",
]

PAGE_ICONS = {
    "Overview": "⌂",
    "Dataset Studio": "▤",
    "Training Lab": "ϟ",
    "Model Evaluation": "▥",
    "Model Registry": "⬡",
    "Deployment Hub": "⇧",
    "Model Insights": "✧",
    "Live Monitoring": "◉",
}


def apply_cyber_prism_theme():
    """Apply the global Cyber Prism theme."""

    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

        :root {
            --bg: #050611;
            --navy: #080B1B;
            --indigo: #10102B;
            --purple-dark: #1B103A;
            --surface: #171B35;

            --violet: #8B35FF;
            --purple: #B026FF;
            --blue: #326BFF;
            --cyan: #00D9FF;
            --aqua: #00F5D4;
            --pink: #FF3CAC;
            --magenta: #E83EFF;
            --coral: #FF5C7A;
            --orange: #FF8A24;
            --gold: #FFC247;
            --green: #00D68F;
            --lime: #B7F34A;
            --lavender: #C5A6FF;

            --white: #F5F7FF;
            --muted: #AAB2D5;
            --border: rgba(159, 130, 255, 0.22);
        }

        /* Main application background */
        .stApp {
            background:
                radial-gradient(ellipse at 10% 5%, rgba(139,53,255,.17), transparent 32%),
                radial-gradient(ellipse at 90% 15%, rgba(0,217,255,.12), transparent 30%),
                radial-gradient(ellipse at 50% 95%, rgba(255,60,172,.09), transparent 35%),
                var(--bg);
            color: var(--white);
            font-family: 'Inter', sans-serif;
        }

        [data-testid="stHeader"] {
            background: rgba(5,6,17,.72);
        }

        [data-testid="stSidebar"] {
            display: none !important;
        }

        [data-testid="collapsedControl"] {
            display: none !important;
        }

        .block-container {
            max-width: 1500px;
            padding-top: 1.5rem;
            padding-bottom: 3rem;
        }

        h1, h2, h3, h4 {
            font-family: 'Space Grotesk', sans-serif !important;
            color: var(--white) !important;
        }

        p, label, span {
            color: inherit;
        }

        /* Top navigation container */
        .mf-brand {
            padding-top: 7px;
            line-height: 1.2;
        }

        .mf-logo {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 25px;
            font-weight: 800;
            letter-spacing: -1px;
            background: linear-gradient(100deg, #8B35FF, #00D9FF, #FF3CAC);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .mf-tagline {
            color: #AAB2D5;
            font-size: 10px;
            letter-spacing: 1.5px;
            text-transform: uppercase;
        }

        /* Buttons: high contrast and visible */
        div.stButton > button {
            min-height: 43px;
            width: 100%;
            border-radius: 12px;
            border: 1px solid rgba(166, 120, 255, .55);
            background: linear-gradient(110deg, #7025E8, #B026FF 55%, #326BFF);
            color: #FFFFFF !important;
            font-weight: 700;
            font-size: 13px;
            box-shadow: 0 0 16px rgba(139,53,255,.25);
            transition: all .25s ease;
        }

        div.stButton > button p {
            color: #FFFFFF !important;
        }

        div.stButton > button:hover {
            transform: translateY(-3px);
            border-color: #00D9FF;
            box-shadow:
                0 0 12px rgba(0,217,255,.35),
                0 0 28px rgba(176,38,255,.3);
            color: white !important;
        }

        div.stButton > button:focus {
            outline: 2px solid #00D9FF !important;
            outline-offset: 3px;
        }

        /* Inputs and dropdowns */
        div[data-baseweb="select"] > div,
        div[data-baseweb="input"] > div,
        div[data-baseweb="textarea"] > div {
            background: #171B35 !important;
            border: 1px solid rgba(139,53,255,.5) !important;
            border-radius: 10px !important;
            color: white !important;
        }

        input, textarea {
            color: white !important;
        }

        [data-baseweb="select"] * {
            color: white !important;
        }

        /* File uploader */
        [data-testid="stFileUploader"] {
            background: linear-gradient(135deg,
                rgba(50,107,255,.12),
                rgba(139,53,255,.13),
                rgba(0,217,255,.08));
            border: 1px dashed #8B35FF;
            border-radius: 16px;
            padding: 14px;
        }

        [data-testid="stFileUploader"] button {
            background: linear-gradient(90deg, #326BFF, #8B35FF) !important;
            color: white !important;
            border: none !important;
        }

        /* Dataframes */
        [data-testid="stDataFrame"] {
            border: 1px solid var(--border);
            border-radius: 14px;
            overflow: hidden;
        }

        /* Tabs */
        button[data-baseweb="tab"] {
            color: #AAB2D5 !important;
            font-weight: 600;
        }

        button[data-baseweb="tab"][aria-selected="true"] {
            color: #00D9FF !important;
            border-bottom-color: #00D9FF !important;
        }

        /* Metrics */
        [data-testid="stMetric"] {
            background: linear-gradient(145deg,
                rgba(23,27,53,.96),
                rgba(27,16,58,.88));
            border: 1px solid rgba(139,53,255,.35);
            border-radius: 15px;
            padding: 17px;
            box-shadow: 0 8px 25px rgba(0,0,0,.18);
        }

        [data-testid="stMetricLabel"] {
            color: #AAB2D5 !important;
        }

        [data-testid="stMetricValue"] {
            color: #F5F7FF !important;
            font-family: 'Space Grotesk', sans-serif;
        }

        /* Custom reusable cards */
        .mf-card {
            position: relative;
            background: linear-gradient(145deg,
                rgba(23,27,53,.95),
                rgba(16,16,43,.88));
            border: 1px solid rgba(139,53,255,.35);
            border-radius: 18px;
            padding: 22px;
            min-height: 125px;
            overflow: hidden;
            transition: transform .3s ease, border-color .3s ease,
                        box-shadow .3s ease;
        }

        .mf-card:hover {
            transform: translateY(-5px);
            border-color: rgba(0,217,255,.75);
            box-shadow: 0 12px 35px rgba(50,107,255,.15);
        }

        .mf-card h3 {
            font-size: 17px;
            margin: 0 0 8px 0;
        }

        .mf-card p {
            color: #AAB2D5;
            font-size: 13px;
            line-height: 1.6;
        }

        .mf-icon {
            font-size: 30px;
            margin-bottom: 12px;
        }

        .mf-gradient-text {
            background: linear-gradient(100deg,
                #B026FF, #FF3CAC, #00D9FF, #00F5D4);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        /* Hero section */
        .mf-hero {
            position: relative;
            overflow: hidden;
            padding: 38px 32px;
            border: 1px solid rgba(139,53,255,.35);
            border-radius: 22px;
            background:
                radial-gradient(circle at 85% 30%, rgba(0,217,255,.19), transparent 30%),
                radial-gradient(circle at 70% 80%, rgba(255,60,172,.17), transparent 32%),
                linear-gradient(120deg, #10102B, #1B103A 60%, #080B1B);
            box-shadow: 0 15px 45px rgba(0,0,0,.25);
        }

        .mf-hero h1 {
            font-size: clamp(32px, 5vw, 57px);
            line-height: 1.12;
            font-weight: 800;
            letter-spacing: -2px;
            margin: 12px 0;
        }

        .mf-hero p {
            color: #C3C9E2;
            font-size: 15px;
            max-width: 620px;
            line-height: 1.8;
        }

        .mf-eyebrow {
            display: inline-block;
            padding: 7px 13px;
            border: 1px solid rgba(0,217,255,.5);
            border-radius: 30px;
            color: #00D9FF;
            background: rgba(0,217,255,.08);
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 1px;
        }

        /* Workflow cards */
        .mf-workflow {
            border-radius: 16px;
            padding: 18px;
            min-height: 130px;
            background: #10102B;
            border: 1px solid var(--accent);
            box-shadow: inset 0 0 22px color-mix(in srgb, var(--accent) 12%, transparent);
            transition: .25s ease;
        }

        .mf-workflow:hover {
            transform: translateY(-4px);
            box-shadow: 0 0 25px color-mix(in srgb, var(--accent) 25%, transparent);
        }

        .mf-workflow .symbol {
            color: var(--accent);
            font-size: 29px;
        }

        .mf-workflow strong {
            display: block;
            color: #FFFFFF;
            margin: 8px 0 5px;
        }

        .mf-workflow small {
            color: #AAB2D5;
            line-height: 1.5;
        }

        /* Popup-like containers */
        [data-testid="stPopover"] button {
            background: #171B35 !important;
            border: 1px solid #8B35FF !important;
            color: white !important;
        }

        /* Progress bar */
        [data-testid="stProgressBar"] > div > div {
            background: linear-gradient(90deg, #8B35FF, #FF3CAC, #00D9FF);
        }

        /* Checkboxes and radio controls */
        [data-testid="stCheckbox"] label,
        [data-testid="stRadio"] label {
            color: #E6E9FA !important;
        }

        /* Scrollbar */
        ::-webkit-scrollbar {
            width: 8px;
            height: 8px;
        }

        ::-webkit-scrollbar-track {
            background: #080B1B;
        }

        ::-webkit-scrollbar-thumb {
            background: linear-gradient(#8B35FF, #00D9FF);
            border-radius: 10px;
        }

        /* Motion */
        @keyframes mf-glow {
            0%, 100% { opacity: .65; }
            50% { opacity: 1; }
        }

        @keyframes mf-float {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-8px); }
        }

        .mf-floating {
            animation: mf-float 5s ease-in-out infinite;
        }

        .mf-glowing {
            animation: mf-glow 3s ease-in-out infinite;
        }

        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after {
                animation-duration: .01ms !important;
                transition-duration: .01ms !important;
            }
        }

        @media (max-width: 900px) {
            .block-container {
                padding-left: 1rem;
                padding-right: 1rem;
            }

            .mf-hero {
                padding: 25px 20px;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _change_page(page):
    st.session_state["modelflow_page"] = page


def render_top_navigation():
    """Render horizontal navigation and return the selected page."""

    if "modelflow_page" not in st.session_state:
        st.session_state["modelflow_page"] = "Overview"

    current_page = st.session_state["modelflow_page"]

    with st.container():
        brand_col, *nav_cols = st.columns(
            [1.45] + [1] * len(PAGES),
            vertical_alignment="center",
        )

        with brand_col:
            st.markdown(
                """
                <div class="mf-brand">
                    <div class="mf-logo">✦ ModelFlow AI</div>
                    <div class="mf-tagline">Build · Train · Deploy</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        for col, page in zip(nav_cols, PAGES):
            with col:
                icon = PAGE_ICONS[page]
                st.button(
                    f"{icon} {page}",
                    key=f"mf_nav_{page}",
                    type="primary" if current_page == page else "secondary",
                    on_click=_change_page,
                    args=(page,),
                    use_container_width=True,
                )

    st.markdown(
        """
        <div style="
            height:1px;
            margin:12px 0 25px;
            background:linear-gradient(90deg,
            transparent,#8B35FF,#00D9FF,#FF3CAC,transparent);
            opacity:.7;">
        </div>
        """,
        unsafe_allow_html=True,
    )

    return st.session_state["modelflow_page"]


def render_home_hero():
    """Render the Cyber Prism homepage hero section."""

    st.markdown(
        """
        <div class="mf-hero">
            <div class="mf-eyebrow">✦ NEXT-GEN ML PLATFORM</div>
            <h1>
                Engineer.
                <span style="color:#FF3CAC;">Train.</span>
                <span class="mf-gradient-text">Deploy.</span>
            </h1>
            <p>
                ModelFlow AI empowers you to build, train and deploy
                machine learning models with unparalleled ease and power.
            </p>
            <div style="
                margin-top:22px;
                font-size:13px;
                color:#00D9FF;
                font-weight:700;">
                BUILD YOUR NEXT MACHINE LEARNING PROJECT →
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_workflow_cards():
    """Render navigation cards for the main ML workflow."""

    st.markdown("## Your Complete ML Workflow")
    st.caption("From data preparation to deployment — all in one workspace.")

    workflow = [
        ("Dataset Studio", "☁", "Upload, explore and clean your data", "#00D9FF"),
        ("Training Lab", "ϟ", "Train machine learning models", "#FF3CAC"),
        ("Model Evaluation", "▥", "Compare model performance", "#00F5D4"),
        ("Model Registry", "⬡", "Manage saved ML models", "#FFC247"),
        ("Deployment Hub", "⇧", "Deploy and access your models", "#00D68F"),
    ]

    cols = st.columns(5)

    for col, (name, icon, description, accent) in zip(cols, workflow):
        with col:
            st.markdown(
                f"""
                <div class="mf-workflow" style="--accent:{accent};">
                    <div class="symbol">{icon}</div>
                    <strong>{name}</strong>
                    <small>{description}</small>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if st.button(
                f"Open {name}",
                key=f"workflow_{name}",
                use_container_width=True,
            ):
                _change_page(name)
                st.rerun()
