import streamlit as st
import sys
import os
import plotly.graph_objects as go

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db import get_stats, get_user_history
from styles import load_css, page_header, footer

st.set_page_config(page_title="Dashboard", page_icon="🏠", layout="wide")
load_css()

if "user" not in st.session_state:
    st.warning("Please log in from the home page.")
    st.stop()

user = st.session_state["user"]
page_header(f"👋 Welcome, {user['username']}", "Your personal fraud detection dashboard")

stats = get_stats(user["id"])
history = get_user_history(user["id"])

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(f'<div class="metric-card"><h3>📁 Total Scans</h3><h2>{stats["total"]}</h2></div>', unsafe_allow_html=True)
with c2:
    st.markdown(f'<div class="metric-card"><h3>⚠️ Fraud Detected</h3><h2>{stats["fraud"]}</h2></div>', unsafe_allow_html=True)
with c3:
    st.markdown(f'<div class="metric-card"><h3>✅ Legitimate</h3><h2>{stats["legit"]}</h2></div>', unsafe_allow_html=True)
with c4:
    st.markdown(f'<div class="metric-card"><h3>📊 Avg Confidence</h3><h2>{stats["avg_confidence"]*100:.0f}%</h2></div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

if stats["total"] == 0:
    st.info("📭 No analyses yet. Go to **🔍 Analyze** to scan your first job posting.")
    footer()
    st.stop()

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("#### 🥧 Fraud vs Legitimate")
    fig = go.Figure(data=[go.Pie(
        labels=["Fraudulent", "Legitimate"],
        values=[stats["fraud"], stats["legit"]],
        hole=0.55,
        marker=dict(colors=["#ef4444", "#10b981"])
    )])
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=320,
        showlegend=True,
        margin=dict(l=10, r=10, t=10, b=10)
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("#### 📈 Confidence Trend (Last 20)")
    recent = history[:20][::-1]
    if recent:
        files = [r[1][:15] for r in recent]
        confs = [r[3] * 100 for r in recent]
        colors = ["#ef4444" if r[2] == 1 else "#10b981" for r in recent]

        fig2 = go.Figure(data=[go.Bar(
            x=files, y=confs, marker_color=colors,
            hovertemplate="%{x}<br>Confidence: %{y:.1f}%<extra></extra>"
        )])
        fig2.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            height=320,
            xaxis_title="File",
            yaxis_title="Confidence %",
            margin=dict(l=10, r=10, t=10, b=10)
        )
        st.plotly_chart(fig2, use_container_width=True)

st.markdown("#### 🕐 Recent Activity")
if history:
    import pandas as pd
    df = pd.DataFrame(history[:10], columns=["ID", "File", "Prediction", "Confidence", "Snippet", "Time"])
    df["Result"] = df["Prediction"].apply(lambda x: "⚠️ Fraud" if x == 1 else "✅ Legit")
    df["Confidence"] = df["Confidence"].apply(lambda x: f"{x*100:.1f}%")
    df["Time"] = pd.to_datetime(df["Time"]).dt.strftime("%d-%b %H:%M")
    st.dataframe(df[["File", "Result", "Confidence", "Time"]], use_container_width=True, hide_index=True)

footer()