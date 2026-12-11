import base64
import random

import streamlit as st


def _network_svg():
    """Floating neural network used as the page background."""
    rnd = random.Random(7)
    layers = [
        [(x + rnd.randint(-30, 30), 90 + i * 180 + rnd.randint(-30, 30)) for i in range(5)]
        for x in (140, 480, 820, 1160, 1480)
    ]
    lines, nodes = [], []
    for left, right in zip(layers, layers[1:]):
        for x1, y1 in left:
            for x2, y2 in rnd.sample(right, 2):
                path = f"M{x1} {y1}L{x2} {y2}"
                lines.append(f'<path d="{path}" stroke="#007BA7" stroke-opacity=".22"/>')
                if rnd.random() < 0.4:
                    color = rnd.choice(["#FF2D95", "#3FC4F0"])
                    lines.append(
                        f'<circle r="2.5" fill="{color}"><animateMotion path="{path}" '
                        f'dur="{rnd.uniform(3, 7):.1f}s" repeatCount="indefinite"/></circle>'
                    )
    for layer in layers:
        for x, y in layer:
            color = rnd.choice(["#007BA7", "#007BA7", "#FF2D95"])
            nodes.append(
                f'<circle cx="{x}" cy="{y}" r="5" fill="{color}" opacity=".7">'
                f'<animate attributeName="r" values="4;8;4" '
                f'dur="{rnd.uniform(3, 6):.1f}s" repeatCount="indefinite"/></circle>'
            )
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" '
        'preserveAspectRatio="xMidYMid slice" fill="none">'
        + "".join(lines + nodes)
        + "</svg>"
    )
    return base64.b64encode(svg.encode()).decode()


def apply_style():
    css = """
    <style>
    .stApp {
        background:
            url("data:image/svg+xml;base64,__NET__") center / cover fixed,
            radial-gradient(circle at 8% 0%, rgba(0,123,167,.35), transparent 40%),
            radial-gradient(circle at 95% 90%, rgba(255,45,149,.22), transparent 40%),
            #0A0A0A !important;
    }
    header[data-testid="stHeader"] { background: transparent !important; }

    /* Radio buttons -> tab buttons */
    div[role="radiogroup"] { gap: 10px !important; flex-wrap: wrap; }
    div[role="radiogroup"] label {
        background: #111A1F !important;
        border: 1px solid #007BA7 !important;
        border-radius: 10px !important;
        padding: 10px 18px !important;
        margin: 0 !important;
        cursor: pointer;
        transition: transform .2s, box-shadow .2s;
    }
    label[data-testid="stRadioOption"] > div > div:first-child:not([data-testid]),
    label[data-baseweb="radio"] > div:first-child {
        display: none !important;
    }
    div[role="radiogroup"] label p { color: #F5F7FA !important; font-weight: 600; }
    div[role="radiogroup"] label:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 22px rgba(0,123,167,.55);
    }
    div[role="radiogroup"] label:has(input:checked) {
        background: #FF2D95 !important;
        border-color: #FF2D95 !important;
        box-shadow: 0 0 24px rgba(255,45,149,.65);
    }
    div[role="radiogroup"] label:has(input:checked) p { color: #0A0A0A !important; }

    /* Buttons: solid, with shine sweep on hover */
    .stButton > button, .stDownloadButton > button, .stFormSubmitButton > button {
        position: relative;
        overflow: hidden;
        background: #FF2D95 !important;
        border: 0 !important;
        border-radius: 10px !important;
        padding: .7rem 1.5rem !important;
        transition: transform .15s, box-shadow .2s;
    }
    .stButton > button *, .stDownloadButton > button *, .stFormSubmitButton > button * {
        color: #0A0A0A !important;
        font-weight: 700 !important;
    }
    .stButton > button::after, .stDownloadButton > button::after,
    .stFormSubmitButton > button::after {
        content: "";
        position: absolute;
        top: 0; left: -80%;
        width: 50%; height: 100%;
        background: linear-gradient(100deg, transparent, rgba(255,255,255,.75), transparent);
        transform: skewX(-20deg);
    }
    .stButton > button:hover, .stDownloadButton > button:hover,
    .stFormSubmitButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 0 28px rgba(255,45,149,.75);
    }
    .stButton > button:hover::after, .stDownloadButton > button:hover::after,
    .stFormSubmitButton > button:hover::after { left: 130%; transition: left .6s; }
    .stButton > button:active { transform: scale(.96); }
    </style>
    """
    st.markdown(css.replace("__NET__", _network_svg()), unsafe_allow_html=True)