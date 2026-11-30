import streamlit as st
import sys
import os
import pandas as pd
import plotly.graph_objects as go

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db import get_user_history
from styles import load_css, page_header, footer

st.set_page_config(page_title="History", page_icon="📊", layout="wide")
load_css()

if "user" not in st.session_state:
    st.warning("Please log in from the home page.")
    st.stop()

page_header("📊 Analysis History", "All your past job posting scans")

history = get_user_history(st.session_state["user"]["id"])

if not history:
    st.info("📭 No history yet. Go analyze some job postings!")
    footer()
    st.stop()

df = pd.DataFrame(history, columns=["ID", "File", "Prediction", "Confidence", "Snippet", "Time"])
df["Result"] = df["Prediction"].apply(lambda x: "Fraud" if x == 1 else "Legit")
df["Confidence %"] = (df["Confidence"] * 100).round(2)
df["Date"] = pd.to_datetime(df["Time"]).dt.strftime("%d-%b-%Y %H:%M")

c1, c2 = st.columns([1, 3])
with c1:
    filt = st.selectbox("Filter", ["All", "Fraud only", "Legit only"])
with c2:
    search = st.text_input("🔍 Search by filename", "")

view = df.copy()
if filt == "Fraud only":
    view = view[view["Prediction"] == 1]
elif filt == "Legit only":
    view = view[view["Prediction"] == 0]
if search:
    view = view[view["File"].str.contains(search, case=False, na=False)]

st.markdown(f"**{len(view)}** results")
st.dataframe(
    view[["File", "Result", "Confidence %", "Date"]],
    use_container_width=True,
    hide_index=True
)

st.markdown("#### 📈 Timeline")
if len(view) > 1:
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=pd.to_datetime(view["Time"]),
        y=view["Confidence %"],
        mode="lines+markers",
        marker=dict(
            size=10,
            color=["#ef4444" if p == 1 else "#10b981" for p in view["Prediction"]]
        ),
        line=dict(color="#667eea", width=2)
    ))
    fig.update_layout(
        template="plotly_dark",
        height=350,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis_title="Date",
        yaxis_title="Confidence %"
    )
    st.plotly_chart(fig, use_container_width=True)
elif len(view) == 1:
    st.info("Need at least 2 data points to draw a timeline.")
else:
    st.info("No matching results.")

footer()