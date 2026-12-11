import base64

import streamlit as st
import pandas as pd
from style_v2 import apply_style

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="ModelFlow AI | ML Engineering Platform",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# IMPORT EXISTING PROJECT MODULES
# --------------------------------------------------

from dataset_studio import render_dataset_studio
from training_lab import render_training_lab
from model_evaluation import render_model_evaluation
from model_registry_page import render_model_registry
from deployment_hub import render_deployment_hub
from model_insights import render_model_insights
from live_monitoring import render_live_monitoring


# --------------------------------------------------
# NEON THEME
# --------------------------------------------------

st.markdown("""
<style>
@import url('https://api.fontshare.com/v2/css?f[]=clash-display@600,700&f[]=satoshi@400,500,700&display=swap');

#MainMenu, footer, header,
[data-testid="stSidebar"], [data-testid="collapsedControl"], [data-testid="stToolbar"] { display: none !important; }

.block-container { max-width: 1320px; padding-top: 1.5rem; padding-bottom: 3rem; }
.stApp { color: #F5F7FA; }
.stApp p, .stApp label, .stApp input, .stApp button { font-family: 'Satoshi', 'Segoe UI', sans-serif; }
.stApp h1, .stApp h2, .stApp h3, .brand, .section-heading, .metric-value, .workflow-title {
    font-family: 'Clash Display', 'Segoe UI', sans-serif !important;
}

/* HEADER */
.brand { font-size: 28px; font-weight: 700; color: #F5F7FA; }
.brand b { color: #FF2D95; }
.brand-subtitle { color: #8FA6B2; font-size: 13px; }
.status { float: right; margin-top: 8px; padding: 8px 16px; border-radius: 30px;
    border: 1px solid #007BA7; background: #0C181E; font-size: 13px; font-weight: 700; }
.status i { display: inline-block; width: 8px; height: 8px; margin-right: 8px;
    border-radius: 50%; background: #3FC4F0; animation: pulse 1.8s infinite; }
@keyframes pulse { 0% { box-shadow: 0 0 0 0 rgba(63,196,240,.8); }
    100% { box-shadow: 0 0 0 10px rgba(63,196,240,0); } }

/* HERO */
.hero-tag { color: #3FC4F0; font-size: 14px; font-weight: 700; margin-top: 28px; }
.hero-title { font-family: 'Clash Display', 'Segoe UI', sans-serif;
    font-size: clamp(32px, 3.5vw, 48px); font-weight: 700; line-height: 1.08; margin: 12px 0 18px; }
.hero-title span { background: linear-gradient(90deg, #3FC4F0, #FF2D95, #3FC4F0);
    background-size: 200% auto; -webkit-background-clip: text; background-clip: text;
    -webkit-text-fill-color: transparent; animation: shine 4s linear infinite; }
@keyframes shine { to { background-position: -200% center; } }
.hero-text { font-size: 17px; line-height: 1.7; color: #C5D2D9 !important; max-width: 540px; }
.hero-art { width: 100%; animation: float 6s ease-in-out infinite; }
@keyframes float { 50% { transform: translateY(-12px); } }

/* SECTIONS */
.section-heading { font-size: 28px; font-weight: 700; margin-top: 44px; }
.section-caption { color: #8FA6B2; font-size: 14px; margin-bottom: 10px; }

/* CARDS */
.metric-card, .workflow-card {
    border: 1px solid rgba(0,123,167,.65); border-radius: 16px;
    background: rgba(13,22,27,.88); transition: transform .25s, box-shadow .25s, border-color .25s;
}
.metric-card { padding: 20px 22px; border-top: 4px solid var(--accent); }
.metric-label { color: #9DB1BC; font-size: 14px; }
.metric-value { color: var(--accent); font-size: 30px; font-weight: 700; }
.workflow-card { min-height: 175px; margin-bottom: 6px; padding: 22px; }
.workflow-step { color: var(--accent); font-size: 13px; font-weight: 700; }
.workflow-title { font-size: 20px; font-weight: 600; margin: 8px 0; }
.workflow-description { color: #AFC0C9; font-size: 14px; line-height: 1.6; }
.metric-card:hover, .workflow-card:hover {
    transform: translateY(-5px); border-color: #FF2D95; box-shadow: 0 12px 34px rgba(255,45,149,.25);
}

/* NAVIGATION */
.st-key-modelflow_nav_v2 { margin: 14px 0 6px; padding: 8px; border-radius: 16px;
    background: rgba(13,22,27,.92); border: 1px solid #007BA7; }
.st-key-modelflow_nav_v2 button { min-height: 44px; flex: 1 1 auto; padding: 0 10px !important; white-space: nowrap; border: 0 !important; background: transparent;
    border-radius: 10px !important; margin: 2px !important; transition: background .2s, box-shadow .2s; }
.st-key-modelflow_nav_v2 [role="radiogroup"], .st-key-modelflow_nav_v2 [data-testid="stButtonGroup"] > div { width: 100%; gap: 0 !important; padding: 0; border: 0; background: none; }
.st-key-modelflow_nav_v2 button p { font-size: 14px; font-weight: 700; color: #F5F7FA; }
.st-key-modelflow_nav_v2 button:hover { background: #007BA7; box-shadow: 0 0 20px rgba(0,123,167,.8); }
.st-key-modelflow_nav_v2 button[data-testid$="Active"],
.st-key-modelflow_nav_v2 button[aria-checked="true"],
.st-key-modelflow_nav_v2 button[data-selected="true"],
.st-key-modelflow_nav_v2 label[data-selected="true"] {
    background: #FF2D95 !important; box-shadow: 0 0 22px rgba(255,45,149,.7); }
.st-key-modelflow_nav_v2 [data-testid$="Active"] p,
.st-key-modelflow_nav_v2 [aria-checked="true"] p,
.st-key-modelflow_nav_v2 [data-selected="true"] p { color: #0A0A0A !important; }

/* BUTTONS */
.stButton > button { min-height: 48px; }
.stButton > button[data-testid="stBaseButton-secondary"] {
    background: #007BA7 !important; }
.stButton > button[data-testid="stBaseButton-secondary"] * { color: #FFFFFF !important; }
.stButton > button[data-testid="stBaseButton-secondary"]:hover {
    box-shadow: 0 0 26px rgba(0,123,167,.95); }

/* GLITTER */
.stButton > button::before {
    content: ""; position: absolute; inset: 0; opacity: 0; pointer-events: none;
    background:
        radial-gradient(circle at 12% 30%, #fff 0 2px, transparent 3px),
        radial-gradient(circle at 30% 75%, #fff 0 1px, transparent 2px),
        radial-gradient(circle at 68% 22%, #fff 0 1.5px, transparent 3px),
        radial-gradient(circle at 88% 65%, #fff 0 2px, transparent 3px);
}
.stButton > button:hover::before { animation: twinkle .9s ease-in-out infinite alternate; }
.stButton > button:active::before { opacity: 1; transform: scale(1.5); }
@keyframes twinkle { from { opacity: .2; } to { opacity: 1; } }

/* TEXT SWAP on the two main buttons */
.st-key-hero_start button p, .st-key-hero_tour button p {
    position: relative; transition: transform .3s; }
.st-key-hero_start button p::after, .st-key-hero_tour button p::after {
    position: absolute; left: 0; right: 0; top: 48px; white-space: nowrap; text-align: center; }
.st-key-hero_start button p::after { content: "Let's go →"; }
.st-key-hero_tour button p::after { content: "Show me →"; }
.st-key-hero_start button:hover p, .st-key-hero_tour button:hover p { transform: translateY(-48px); }

/* POPUPS */
div:has(> section[role="dialog"]), div[role="dialog"] {
    background: #0D161B !important; border: 2px solid transparent !important; border-radius: 20px !important;
    background: linear-gradient(#0D161B, #0D161B) padding-box,
        linear-gradient(135deg, #007BA7, #FF2D95) border-box !important;
    box-shadow: 0 0 60px rgba(255,45,149,.35); animation: pop .35s cubic-bezier(.2,1.4,.4,1);
}
@keyframes pop { from { opacity: 0; transform: scale(.85) translateY(30px); } }

/* INPUTS AND TABLES */
.stTextInput input, .stNumberInput input, .stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    background: #0F1C22 !important; color: #F5F7FA !important;
    border-color: #007BA7 !important; border-radius: 10px !important;
}
[data-testid="stDataFrame"] { border: 1px solid #007BA7; border-radius: 12px; }
hr { border-color: rgba(0,123,167,.4); }

.footer { text-align: center; margin-top: 50px; padding-top: 22px;
    border-top: 1px solid rgba(0,123,167,.4); color: #8FA6B2; font-size: 13px; }

@media (prefers-reduced-motion: reduce) { * { animation: none !important; transition: none !important; } }
</style>
""", unsafe_allow_html=True)
apply_style()


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "modelflow_page" not in st.session_state:
    st.session_state["modelflow_page"] = "Overview"


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def get_dataset_rows():

    dataset = st.session_state.get(
        "modelflow_cleaned_dataset"
    )

    if dataset is None:
        dataset = st.session_state.get(
            "modelflow_reference_dataset"
        )

    if isinstance(dataset, pd.DataFrame):
        return len(dataset)

    return 0


def get_training_count():

    results = st.session_state.get(
        "modelflow_training_results"
    )

    if isinstance(results, (list, tuple, dict)):
        return len(results)

    return 0


def get_model_status():

    model = st.session_state.get(
        "modelflow_best_model"
    )

    if model is not None:
        return "Available"

    return "Not trained"


# --------------------------------------------------
# PAGE CHANGE AND POPUPS
# --------------------------------------------------

def go_to(page):

    st.session_state["modelflow_page"] = page


@st.dialog("How ModelFlow AI works")
def show_tour():

    st.markdown(
        "1. **Dataset Studio**: upload and clean your CSV\n"
        "2. **Training Lab**: train and compare algorithms\n"
        "3. **Model Evaluation**: check the metrics\n"
        "4. **Model Registry**: manage trained models\n"
        "5. **Deployment Hub**: deploy through an API\n"
        "6. **Model Insights**: understand predictions\n"
        "7. **Live Monitoring**: watch model behaviour"
    )

    if st.button("Start with Dataset Studio", type="primary",
                 key="tour_go", use_container_width=True):
        go_to("Dataset Studio")
        st.rerun()


@st.dialog("Module details")
def show_module(step, title, description):

    st.caption(f"Step {step} of 7")
    st.subheader(title)
    st.write(description)

    if st.button(f"Open {title}", type="primary",
                 key="module_go", use_container_width=True):
        go_to(title)
        st.rerun()


# --------------------------------------------------
# HERO ARTWORK (animated ML pipeline)
# --------------------------------------------------

def pipeline_image():

    nodes = [
        ("Data", 90, 90, "#007BA7"),
        ("Train", 330, 60, "#FF2D95"),
        ("Evaluate", 450, 210, "#007BA7"),
        ("Deploy", 280, 340, "#FF2D95"),
        ("Monitor", 90, 260, "#007BA7"),
    ]

    parts = []

    for i, (_, x1, y1, _c) in enumerate(nodes):
        _, x2, y2, color = nodes[(i + 1) % len(nodes)]
        path = f"M{x1} {y1}Q280 200 {x2} {y2}"
        parts.append(
            f'<path d="{path}" fill="none" stroke="#3FC4F0" stroke-opacity=".45" '
            f'stroke-width="2" stroke-dasharray="6 8">'
            f'<animate attributeName="stroke-dashoffset" values="28;0" dur="1.4s" '
            f'repeatCount="indefinite"/></path>'
            f'<circle r="6" fill="{color}"><animateMotion path="{path}" dur="2.8s" '
            f'begin="{i * 0.5}s" repeatCount="indefinite"/></circle>'
        )

    for i, (name, x, y, color) in enumerate(nodes):
        parts.append(
            f'<circle cx="{x}" cy="{y}" r="48" fill="none" stroke="{color}">'
            f'<animate attributeName="r" values="46;62" dur="2.4s" begin="{i * 0.4}s" '
            f'repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0" '
            f'dur="2.4s" begin="{i * 0.4}s" repeatCount="indefinite"/></circle>'
            f'<circle cx="{x}" cy="{y}" r="46" fill="#0D161B" stroke="{color}" stroke-width="3"/>'
            f'<text x="{x}" y="{y + 5}" text-anchor="middle" fill="#F5F7FA" '
            f'font-family="Segoe UI, sans-serif" font-size="15" font-weight="700">{name}</text>'
        )

    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 410">'
        + "".join(parts)
        + "</svg>"
    )

    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


# --------------------------------------------------
# TOP HEADER
# --------------------------------------------------

def render_header():

    col1, col2 = st.columns([3, 1])

    with col1:
        st.markdown("""
        <div class="brand">ModelFlow <b>AI</b></div>
        <div class="brand-subtitle">End-to-end machine learning engineering platform</div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(
            '<div class="status"><i></i>System ready</div>',
            unsafe_allow_html=True
        )


# --------------------------------------------------
# OVERVIEW PAGE
# --------------------------------------------------

def render_overview():

    left, right = st.columns([1.15, 1], gap="large")

    with left:
        st.markdown("""
        <div class="hero-tag">AI engineering workspace</div>
        <div class="hero-title">Build. Train. Evaluate.<br><span>Deploy. Monitor.</span></div>
        <p class="hero-text">Take a model from raw CSV to a monitored API
        without leaving one workspace.</p>
        """, unsafe_allow_html=True)

        b1, b2 = st.columns(2)

        with b1:
            st.button(
                "Upload dataset", type="primary", key="hero_start",
                icon=":material/upload_file:", use_container_width=True,
                on_click=go_to, args=("Dataset Studio",)
            )

        with b2:
            if st.button(
                "How it works", key="hero_tour",
                icon=":material/play_circle:", use_container_width=True
            ):
                show_tour()

    with right:
        st.markdown(
            f'<img class="hero-art" src="{pipeline_image()}" alt="ML pipeline">',
            unsafe_allow_html=True
        )

    # METRICS

    st.markdown(
        '<div class="section-heading">Platform Overview</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-caption">'
        'Your current machine learning workspace status'
        '</div>',
        unsafe_allow_html=True
    )

    rows = get_dataset_rows()
    models = get_training_count()
    status = get_model_status()

    c1, c2, c3, c4 = st.columns(4)

    metrics = [
        ("Dataset rows", str(rows), "#3FC4F0"),
        ("Training runs", str(models), "#FF2D95"),
        ("Best model", status, "#3FC4F0"),
        ("Platform", "Active", "#FF2D95")
    ]

    for col, metric in zip([c1, c2, c3, c4], metrics):

        label, value, accent = metric

        with col:
            st.markdown(f"""
            <div class="metric-card" style="--accent:{accent};">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    # WORKFLOW

    st.markdown(
        '<div class="section-heading">ML Engineering Workflow</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-caption">'
        'Move through the complete machine learning lifecycle'
        '</div>',
        unsafe_allow_html=True
    )

    workflow = [
        (
            "Dataset Studio",
            "Upload, inspect, clean and prepare your datasets.",
            "Dataset Studio"
        ),
        (
            "Training Lab",
            "Train and compare machine learning algorithms.",
            "Training Lab"
        ),
        (
            "Model Evaluation",
            "Evaluate model performance using ML metrics.",
            "Model Evaluation"
        ),
        (
            "Model Registry",
            "Manage and access your trained models.",
            "Model Registry"
        ),
        (
            "Deployment Hub",
            "Deploy your trained model through an API.",
            "Deployment Hub"
        ),
        (
            "Model Insights",
            "Understand model predictions and explainability.",
            "Model Insights"
        ),
        (
            "Live Monitoring",
            "Monitor model behaviour and performance.",
            "Live Monitoring"
        )
    ]

    cols = st.columns(4) + st.columns(3)

    for index, item in enumerate(workflow):

        title, description, page = item
        accent = "#FF2D95" if index % 2 else "#3FC4F0"

        with cols[index]:

            st.markdown(f"""
            <div class="workflow-card" style="--accent:{accent};">
                <div class="workflow-step">Step {index + 1}</div>
                <div class="workflow-title">{title}</div>
                <div class="workflow-description">{description}</div>
            </div>
            """, unsafe_allow_html=True)

            open_col, info_col = st.columns([2, 1])

            with open_col:
                st.button(
                    "Open", type="primary", key=f"open_{index}",
                    use_container_width=True, on_click=go_to, args=(page,)
                )

            with info_col:
                if st.button(
                    "Info", key=f"info_{index}",
                    use_container_width=True
                ):
                    show_module(index + 1, title, description)

    # QUICK GUIDE

    st.markdown(
        '<div class="section-heading">Getting Started</div>',
        unsafe_allow_html=True
    )

    st.info(
        "Start with Dataset Studio to upload your CSV dataset. "
        "Then move to Training Lab to train your first ML model."
    )


# --------------------------------------------------
# NAVIGATION
# --------------------------------------------------

def render_navigation():

    pages = [
        "Overview",
        "Dataset Studio",
        "Training Lab",
        "Model Evaluation",
        "Model Registry",
        "Deployment Hub",
        "Model Insights",
        "Live Monitoring"
    ]

    current_page = st.session_state["modelflow_page"]

    if current_page not in pages:
        current_page = "Overview"

    st.session_state["modelflow_nav_v2"] = current_page

    def change_page():
        selected = st.session_state.get("modelflow_nav_v2")
        if selected:
            go_to(selected)

    st.segmented_control(
        "Navigation",
        pages,
        label_visibility="collapsed",
        key="modelflow_nav_v2",
        on_change=change_page
    )


# --------------------------------------------------
# PAGE ROUTER
# --------------------------------------------------

def render_selected_page():

    page = st.session_state["modelflow_page"]

    if page == "Overview":
        render_overview()

    elif page == "Dataset Studio":
        render_dataset_studio()

    elif page == "Training Lab":
        render_training_lab()

    elif page == "Model Evaluation":
        render_model_evaluation()

    elif page == "Model Registry":
        render_model_registry()

    elif page == "Deployment Hub":
        render_deployment_hub()

    elif page == "Model Insights":
        render_model_insights()

    elif page == "Live Monitoring":
        render_live_monitoring()


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

def render_footer():

    st.markdown("""
    <div class="footer">
        ModelFlow AI · Built for the complete ML lifecycle
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# MAIN APPLICATION
# --------------------------------------------------

def main():

    render_header()

    render_navigation()

    render_selected_page()

    render_footer()


if __name__ == "__main__":
    main()