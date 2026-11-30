import streamlit as st
import sys
import os
import base64

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from db import init_db
from auth import register_user, login_user
from styles import load_css, footer


def get_base64_image(image_path):
    """Read an image file and return its base64-encoded string."""
    try:
        with open(image_path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except FileNotFoundError:
        return ""


HERO_IMG_B64 = get_base64_image("app/static/hero.jpg")


# ══════════════════════════════════════════════════════════════
# PAGE CONFIG
# ══════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="Fraudulent Job Posting Detector",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

init_db()
load_css()


# ══════════════════════════════════════════════════════════════
# HERO BANNER — fully transparent so image shows through
# ══════════════════════════════════════════════════════════════
st.markdown("""
<style>
    .hero-banner {
        position: relative;
        background: transparent;
        border-radius: 20px;
        padding: 4rem 2rem;
        text-align: center;
        margin-bottom: 2rem;
        min-height: 380px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        overflow: hidden;
    }
    .hero-banner h1 {
        color: white;
        font-size: 3.4rem;
        margin: 0;
        font-weight: 900;
        text-shadow:
            0 0 25px rgba(239, 68, 68, 1),
            0 0 50px rgba(239, 68, 68, 0.6),
            0 4px 30px rgba(0, 0, 0, 1),
            0 6px 12px rgba(0, 0, 0, 0.9);
        letter-spacing: -1px;
        position: relative;
        z-index: 2;
        animation: pulseGlow 3s ease-in-out infinite;
    }
    .hero-banner p {
        color: white;
        font-size: 1.2rem;
        margin-top: 1rem;
        font-weight: 500;
        text-shadow:
            0 2px 15px rgba(0, 0, 0, 1),
            0 4px 8px rgba(0, 0, 0, 0.9);
        max-width: 720px;
        margin-left: auto;
        margin-right: auto;
        position: relative;
        z-index: 2;
    }
    .hero-banner .badge {
        display: inline-block;
        background: rgba(239, 68, 68, 0.95);
        color: white;
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 2px;
        text-transform: uppercase;
        padding: 0.45rem 1.1rem;
        border-radius: 20px;
        margin-bottom: 1.2rem;
        box-shadow: 0 0 30px rgba(239,68,68,0.9);
        position: relative;
        z-index: 2;
        animation: pulseBadge 2s ease-in-out infinite;
    }

    @keyframes pulseGlow {
        0%, 100% { text-shadow: 0 0 25px rgba(239, 68, 68, 1), 0 0 50px rgba(239, 68, 68, 0.6), 0 4px 30px rgba(0, 0, 0, 1); }
        50% { text-shadow: 0 0 40px rgba(239, 68, 68, 1), 0 0 80px rgba(239, 68, 68, 0.8), 0 4px 30px rgba(0, 0, 0, 1); }
    }
    @keyframes pulseBadge {
        0%, 100% { box-shadow: 0 0 30px rgba(239,68,68,0.9); }
        50% { box-shadow: 0 0 50px rgba(239,68,68,1); }
    }

    .info-strip {
        display: flex;
        justify-content: center;
        gap: 1rem;
        flex-wrap: wrap;
        margin-bottom: 2rem;
    }
    .info-item {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        background: rgba(10, 10, 20, 0.7);
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        border: 1px solid rgba(255,255,255,0.2);
        border-radius: 30px;
        padding: 0.5rem 1.2rem;
        color: white;
        font-size: 0.85rem;
        font-weight: 500;
        box-shadow: 0 6px 20px rgba(0, 0, 0, 0.5);
    }

    .form-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.7rem 1rem;
        border-radius: 12px 12px 0 0;
        font-weight: 700;
        font-size: 1.05rem;
        text-align: center;
        box-shadow: 0 4px 20px rgba(102, 126, 234, 0.6);
    }

    div[data-testid="stTextInput"] input {
        font-size: 0.95rem !important;
        padding: 0.55rem 0.8rem !important;
        background: rgba(10, 10, 20, 0.65) !important;
        color: white !important;
        border: 1px solid rgba(255,255,255,0.2) !important;
        backdrop-filter: blur(8px);
    }
    div[data-testid="stTextInput"] input::placeholder {
        color: rgba(255,255,255,0.5) !important;
    }
    div[data-testid="stForm"] {
        border: none !important;
        padding: 0 !important;
        background: rgba(10, 10, 20, 0.55);
        border-radius: 0 0 12px 12px;
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        border: 1px solid rgba(255,255,255,0.15);
        border-top: none;
        box-shadow: 0 10px 40px rgba(0,0,0,0.6);
    }
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# LOGGED-IN STATE
# ══════════════════════════════════════════════════════════════
if "user" in st.session_state:
    st.markdown("""
    <div class="hero-banner">
        <div class="badge">🟢 ACTIVE SESSION</div>
        <h1>👋 Welcome back!</h1>
        <p>Your session is active. Use the sidebar to navigate to Dashboard, Analyze, or History.</p>
    </div>
    """, unsafe_allow_html=True)

    user = st.session_state["user"]
    st.success(f"You're logged in as **{user['username']}**")

    col1, col2 = st.columns([1, 4])
    with col1:
        if st.button("Logout"):
            del st.session_state["user"]
            st.rerun()

    st.info("👉 Click **🏠 Dashboard** in the sidebar to get started.")
    footer()
    st.stop()


# ══════════════════════════════════════════════════════════════
# HERO BANNER (login/signup page)
# ══════════════════════════════════════════════════════════════
st.markdown("""
<div class="hero-banner">
    <div class="badge">⚠️ Stay Alert · Job Scams Are Rising</div>
    <h1>🛡️ Fake Job Posting Detector</h1>
    <p>Upload any job posting — image or PDF — and our AI instantly tells you if it's
    a scam or a genuine opportunity. Protect your career before you apply.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="info-strip">
    <div class="info-item">🤖 AI-Powered Detection</div>
    <div class="info-item">📷 Image + PDF Support</div>
    <div class="info-item">📊 Risk Analysis Dashboard</div>
    <div class="info-item">🔒 Private History</div>
</div>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# LOGIN + SIGNUP
# ══════════════════════════════════════════════════════════════
col1, spacer, col2 = st.columns([1, 0.08, 1])

with col1:
    st.markdown('<div class="form-header">🔐 Login</div>', unsafe_allow_html=True)
    with st.form("login_form", clear_on_submit=False):
        username = st.text_input("Username", key="login_user", placeholder="Enter your username")
        password = st.text_input("Password", type="password", key="login_pass", placeholder="Enter your password")
        submit = st.form_submit_button("Login", use_container_width=True)

        if submit:
            ok, result = login_user(username, password)
            if ok:
                st.session_state["user"] = result
                st.success(f"Welcome back, {result['username']}!")
                st.rerun()
            else:
                st.error(result)

with col2:
    st.markdown('<div class="form-header">✨ Create Account</div>', unsafe_allow_html=True)
    with st.form("signup_form", clear_on_submit=False):
        new_user = st.text_input("Username", key="signup_user", placeholder="Choose a username")
        new_email = st.text_input("Email", key="signup_email", placeholder="you@example.com")
        new_pass = st.text_input("Password", type="password", key="signup_pass", placeholder="Min 6 characters")
        new_pass2 = st.text_input("Confirm Password", type="password", key="signup_pass2", placeholder="Repeat password")
        submit2 = st.form_submit_button("Sign Up", use_container_width=True)

        if submit2:
            if new_pass != new_pass2:
                st.error("Passwords do not match.")
            else:
                ok, msg = register_user(new_user, new_email, new_pass)
                if ok:
                    st.success(msg)
                else:
                    st.error(msg)


# ══════════════════════════════════════════════════════════════
# INFO CARD
# ══════════════════════════════════════════════════════════════
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
<div class="info-card">
    <b>ℹ️ Why do I need an account?</b><br>
    Your scans are saved to your private history, so you can review past predictions,
    track risk trends over time, and access your analysis anywhere.
</div>
""", unsafe_allow_html=True)

footer()