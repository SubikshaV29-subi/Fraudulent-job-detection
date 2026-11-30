import streamlit as st
import sys
import os
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from styles import load_css, page_header, footer

st.set_page_config(page_title="About", page_icon="ℹ️", layout="wide")
load_css()

page_header("ℹ️ About This Project", "Final Year Project · Fraudulent Job Posting Detection")

st.markdown("### 🎯 Project Overview")
st.markdown("""
This project uses **Machine Learning** and **Natural Language Processing** to automatically
detect fraudulent job postings. Users can upload job advertisement images or PDFs, and the
system predicts whether the posting is genuine or fake with a confidence score.
""")

st.markdown("### 🔬 Methodology")
st.markdown("""
1. **Data Collection** — ESA dataset (17,880 job postings, 866 fraudulent) from Kaggle
2. **NLP Preprocessing** — Lowercasing, URL/email removal, stopword removal, lemmatization
3. **Feature Extraction** — TF-IDF vectorization (5000 features, 1-2 ngrams)
4. **Model Training** — Compared 4 classifiers: Logistic Regression, SVM, Random Forest, Naive Bayes
5. **Best Model** — SVM with class balancing (97.87% accuracy, 0.79 F1)
6. **OCR Layer** — Tesseract (images) + pdfplumber (PDFs) for text extraction
""")

st.markdown("### 🛠️ Tech Stack")
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("""
    **Frontend**
    - Streamlit
    - Plotly (charts)
    - Custom CSS
    """)
with c2:
    st.markdown("""
    **ML / NLP**
    - scikit-learn
    - NLTK
    - TF-IDF
    """)
with c3:
    st.markdown("""
    **Backend / Storage**
    - SQLite (users + history)
    - bcrypt (passwords)
    - pdfplumber + Tesseract
    """)

st.markdown("### 📊 Model Performance")
df = pd.DataFrame({
    "Model": ["Logistic Regression", "SVM 🏆", "Random Forest", "Naive Bayes"],
    "Accuracy": ["96.31%", "97.87%", "97.99%", "96.98%"],
    "F1 (Fraud)": ["0.694", "0.794", "0.755", "0.561"]
})
st.dataframe(df, use_container_width=True, hide_index=True)

st.markdown("### 👨‍🎓 Author")
st.markdown("""
**Final Year Project**  
Department of Computer Science  
Academic Year 2025–2026
""")

footer()