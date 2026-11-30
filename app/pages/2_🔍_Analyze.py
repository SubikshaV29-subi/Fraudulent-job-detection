import streamlit as st
import pickle
import sys
import os
import plotly.graph_objects as go

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.preprocess import clean_text
from src.ocr_utils import extract_text
from db import save_analysis
from styles import load_css, page_header, footer

st.set_page_config(page_title="Analyze", page_icon="🔍", layout="wide")
load_css()

if "user" not in st.session_state:
    st.warning("Please log in from the home page.")
    st.stop()

page_header("🔍 Analyze Job Posting", "Upload an image or PDF to check if the posting is fraudulent")


@st.cache_resource
def load_models():
    with open("models/best_model.pkl", "rb") as f:
        model = pickle.load(f)
    with open("models/tfidf_vectorizer.pkl", "rb") as f:
        tfidf = pickle.load(f)
    return model, tfidf


try:
    model, tfidf = load_models()
except FileNotFoundError:
    st.error("❌ Models not found. Please run `python src/train.py` first.")
    st.stop()

col_left, col_right = st.columns([1, 1], gap="large")

with col_left:
    st.markdown("### 📤 Upload File")
    uploaded = st.file_uploader(
        "Choose a file",
        type=["jpg", "jpeg", "png", "pdf"],
        label_visibility="collapsed"
    )

    if uploaded:
        st.markdown(f"**File:** `{uploaded.name}`  ({uploaded.size/1024:.1f} KB)")
        if not uploaded.name.lower().endswith(".pdf"):
            st.image(uploaded, use_container_width=True)

with col_right:
    st.markdown("### 📊 Prediction Result")

    if uploaded is None:
        st.info("Upload a file to see results.")
    else:
        with st.spinner("Analyzing..."):
            raw_text = extract_text(uploaded)

        if not raw_text.strip():
            st.error("Could not extract text. Try a clearer image.")
        else:
            cleaned = clean_text(raw_text)
            vec = tfidf.transform([cleaned])
            pred = int(model.predict(vec)[0])
            prob = model.predict_proba(vec)[0]

            if pred == 1:
                conf = prob[1] * 100
                st.markdown(
                    f'<div class="result-fraud"><h2>⚠️ FRAUDULENT</h2>'
                    f'<p>Fraud Confidence: <b>{conf:.2f}%</b></p></div>',
                    unsafe_allow_html=True
                )
            else:
                conf = prob[0] * 100
                st.markdown(
                    f'<div class="result-legit"><h2>✅ LEGITIMATE</h2>'
                    f'<p>Legitimacy Confidence: <b>{conf:.2f}%</b></p></div>',
                    unsafe_allow_html=True
                )

            save_analysis(
                st.session_state["user"]["id"],
                uploaded.name,
                pred,
                max(prob),
                raw_text
            )

            fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=max(prob) * 100,
                number={"suffix": "%", "font": {"size": 40, "color": "white"}},
                gauge={
                    "axis": {"range": [0, 100], "tickcolor": "white"},
                    "bar": {"color": "#ef4444" if pred == 1 else "#10b981"},
                    "bgcolor": "rgba(255,255,255,0.05)",
                    "steps": [
                        {"range": [0, 50], "color": "rgba(16,185,129,0.15)"},
                        {"range": [50, 80], "color": "rgba(245,158,11,0.15)"},
                        {"range": [80, 100], "color": "rgba(239,68,68,0.2)"},
                    ],
                }
            ))
            fig.update_layout(
                template="plotly_dark",
                height=280,
                paper_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=20, r=20, t=20, b=20)
            )
            st.plotly_chart(fig, use_container_width=True)

            with st.expander("📝 Extracted Text"):
                st.text(raw_text[:1500])
            with st.expander("🔬 Cleaned Text"):
                st.text(cleaned[:1500])

footer()