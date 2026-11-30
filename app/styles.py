import streamlit as st
import base64


def get_base64_image(image_path):
    """Read image file and return base64 string."""
    try:
        with open(image_path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except FileNotFoundError:
        return ""


def load_css():
    hero_b64 = get_base64_image("app/static/hero.jpg")

    if hero_b64:
        bg_image = f'url("data:image/jpeg;base64,{hero_b64}")'
    else:
        bg_image = 'linear-gradient(135deg, #0f172a 0%, #1e293b 100%)'

    st.markdown(f"""
    <style>
        /* ═══════════════════════════════════════════
           GLOBAL BACKGROUND — bright, clearly visible
           ═══════════════════════════════════════════ */
        .stApp {{
            background-image:
                linear-gradient(rgba(0, 0, 0, 0.35), rgba(0, 0, 0, 0.45)),
                {bg_image};
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
            background-repeat: no-repeat;
        }}

        /* Slight scanline effect — very subtle now */
        .stApp::before {{
            content: "";
            position: fixed;
            top: 0; left: 0; right: 0; bottom: 0;
            background: repeating-linear-gradient(
                0deg,
                rgba(0, 0, 0, 0.05),
                rgba(0, 0, 0, 0.05) 1px,
                transparent 1px,
                transparent 4px
            );
            pointer-events: none;
            z-index: 0;
        }}

        .block-container {{
            padding-top: 2rem;
            max-width: 1200px;
            position: relative;
            z-index: 1;
        }}

        /* ═══════════════════════════════════════════
           FROSTED GLASS PANELS — for readability
           ═══════════════════════════════════════════ */
        .glass-panel {{
            background: rgba(10, 10, 20, 0.55);
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            border: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 16px;
            padding: 1.5rem;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.5);
            margin-bottom: 1.2rem;
        }}

        /* ═══════════════════════════════════════════
           HERO (page_header) — translucent card
           ═══════════════════════════════════════════ */
        .hero {{
            background: linear-gradient(135deg,
                rgba(102, 126, 234, 0.75) 0%,
                rgba(118, 75, 162, 0.75) 100%);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            padding: 2.5rem 2rem;
            border-radius: 20px;
            text-align: center;
            margin-bottom: 2rem;
            box-shadow: 0 15px 50px rgba(0, 0, 0, 0.6);
            border: 1px solid rgba(255, 255, 255, 0.2);
        }}
        .hero h1 {{
            color: white;
            font-size: 2.4rem;
            margin: 0;
            font-weight: 800;
            text-shadow: 0 4px 20px rgba(0, 0, 0, 0.8);
        }}
        .hero p {{
            color: rgba(255, 255, 255, 0.95);
            font-size: 1rem;
            margin-top: 0.6rem;
            text-shadow: 0 2px 10px rgba(0, 0, 0, 0.7);
        }}

        /* ═══════════════════════════════════════════
           CARDS & METRICS (frosted glass)
           ═══════════════════════════════════════════ */
        .metric-card {{
            background: rgba(10, 10, 20, 0.55);
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            border: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 14px;
            padding: 1.3rem;
            text-align: center;
            box-shadow: 0 8px 30px rgba(0, 0, 0, 0.5);
        }}
        .metric-card h3 {{
            color: rgba(255, 255, 255, 0.75);
            font-size: 0.9rem;
            margin: 0;
            font-weight: 500;
        }}
        .metric-card h2 {{
            color: white;
            font-size: 2rem;
            margin: 0.4rem 0 0 0;
            font-weight: 700;
        }}

        .result-fraud {{
            background: linear-gradient(135deg,
                rgba(127, 29, 29, 0.9) 0%,
                rgba(153, 27, 27, 0.9) 100%);
            backdrop-filter: blur(14px);
            border-left: 6px solid #ef4444;
            border-radius: 14px;
            padding: 1.6rem;
            color: white;
            box-shadow: 0 8px 30px rgba(239, 68, 68, 0.5);
        }}
        .result-legit {{
            background: linear-gradient(135deg,
                rgba(6, 78, 59, 0.9) 0%,
                rgba(6, 95, 70, 0.9) 100%);
            backdrop-filter: blur(14px);
            border-left: 6px solid #10b981;
            border-radius: 14px;
            padding: 1.6rem;
            color: white;
            box-shadow: 0 8px 30px rgba(16, 185, 129, 0.5);
        }}
        .result-fraud h2, .result-legit h2 {{
            color: white;
            margin: 0 0 0.4rem 0;
        }}

        .info-card {{
            background: rgba(10, 10, 20, 0.6);
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            border-left: 3px solid #667eea;
            border-radius: 10px;
            padding: 1rem 1.2rem;
            color: rgba(255, 255, 255, 0.95);
            font-size: 0.9rem;
            margin-bottom: 0.8rem;
            box-shadow: 0 6px 20px rgba(0, 0, 0, 0.4);
        }}

        /* ═══════════════════════════════════════════
           TEXT VISIBILITY
           ═══════════════════════════════════════════ */
        h1, h2, h3, h4, h5, h6,
        .stMarkdown, p, label, span {{
            color: rgba(255, 255, 255, 0.97);
            text-shadow: 0 2px 8px rgba(0, 0, 0, 0.8);
        }}

        /* ═══════════════════════════════════════════
           FOOTER
           ═══════════════════════════════════════════ */
        .footer {{
            text-align: center;
            color: rgba(255, 255, 255, 0.7);
            font-size: 0.85rem;
            padding: 2rem 0 1rem 0;
            border-top: 1px solid rgba(255, 255, 255, 0.15);
            margin-top: 3rem;
            text-shadow: 0 2px 8px rgba(0, 0, 0, 0.8);
        }}

        /* ═══════════════════════════════════════════
           BUTTONS
           ═══════════════════════════════════════════ */
        .stButton > button {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 10px;
            padding: 0.6rem 1.5rem;
            font-weight: 600;
            transition: all 0.3s;
            width: 100%;
        }}
        .stButton > button:hover {{
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(102, 126, 234, 0.5);
        }}

        /* ═══════════════════════════════════════════
           SIDEBAR — frosted glass
           ═══════════════════════════════════════════ */
        section[data-testid="stSidebar"] {{
            background: rgba(10, 10, 20, 0.7);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border-right: 1px solid rgba(255, 255, 255, 0.1);
        }}
        section[data-testid="stSidebar"] * {{
            color: rgba(255, 255, 255, 0.95) !important;
        }}

        header[data-testid="stHeader"] {{
            background: transparent;
        }}

        /* Dataframes glassy */
        .stDataFrame {{
            background: rgba(10, 10, 20, 0.55);
            backdrop-filter: blur(10px);
            border-radius: 10px;
        }}

        /* Streamlit alerts — brighter text */
        div[data-testid="stAlert"] {{
            backdrop-filter: blur(10px);
            border-radius: 10px;
        }}

        /* Expander — glassy */
        details {{
            background: rgba(10, 10, 20, 0.5) !important;
            backdrop-filter: blur(10px);
            border-radius: 10px !important;
            border: 1px solid rgba(255, 255, 255, 0.12) !important;
        }}

        /* Text areas and text inside expanders */
        pre, code {{
            color: rgba(255, 255, 255, 0.95) !important;
            text-shadow: none;
        }}
    </style>
    """, unsafe_allow_html=True)


def page_header(title, subtitle):
    st.markdown(f"""
    <div class="hero">
        <h1>{title}</h1>
        <p>{subtitle}</p>
    </div>
    """, unsafe_allow_html=True)


def footer():
    st.markdown("""
    <div class="footer">
        🎓 Fraudulent Job Posting Detection · Final Year Project<br>
        Built with Streamlit · Scikit-learn · NLTK · SQLite
    </div>
    """, unsafe_allow_html=True)