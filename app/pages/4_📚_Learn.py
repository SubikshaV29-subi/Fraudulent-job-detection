import streamlit as st
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from styles import load_css, page_header, footer

st.set_page_config(page_title="Learn", page_icon="📚", layout="wide")
load_css()

page_header("📚 Fake vs Real Job Postings", "Know the warning signs before you apply")

col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown("### ⚠️ Common Signs of FAKE Job Postings")
    st.markdown("""
    <div style='background: rgba(239,68,68,0.1); border-left: 4px solid #ef4444; padding: 1.2rem; border-radius: 10px;'>
    <ul style='color: rgba(255,255,255,0.9); line-height: 1.8;'>
        <li><b>Asks for money</b> — registration fee, training fee, security deposit</li>
        <li><b>Guaranteed high salary</b> for minimal work ("earn $5000/week from home")</li>
        <li><b>No interview</b> or instant hiring without verification</li>
        <li><b>Personal email</b> — Gmail/Yahoo instead of company domain</li>
        <li><b>Vague job description</b> with no specific responsibilities</li>
        <li><b>Urgency</b> — "Apply in 24 hours or lose this opportunity"</li>
        <li><b>Requests sensitive info</b> — bank details, Aadhaar, SSN upfront</li>
        <li><b>Bad grammar</b> and spelling errors throughout the posting</li>
        <li><b>No company website</b> or a recently registered domain</li>
        <li><b>WhatsApp-only contact</b> with no official channel</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("### ✅ Signs of a LEGITIMATE Job Posting")
    st.markdown("""
    <div style='background: rgba(16,185,129,0.1); border-left: 4px solid #10b981; padding: 1.2rem; border-radius: 10px;'>
    <ul style='color: rgba(255,255,255,0.9); line-height: 1.8;'>
        <li><b>Company email domain</b> — e.g., careers@google.com</li>
        <li><b>Detailed job description</b> with specific skills and responsibilities</li>
        <li><b>Interview process</b> mentioned clearly</li>
        <li><b>Salary range</b> consistent with industry standards</li>
        <li><b>Official company website</b> and LinkedIn presence</li>
        <li><b>No payment requested</b> at any stage</li>
        <li><b>Professional tone</b> and correct grammar</li>
        <li><b>Multiple contact channels</b> — email, phone, careers portal</li>
        <li><b>Employee reviews</b> available on Glassdoor/AmbitionBox</li>
        <li><b>Clear application deadline</b> and process</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("### 🚨 What to Do If You Suspect Fraud")
st.info("""
1. **Do not pay** any money — legitimate employers never charge candidates
2. **Verify independently** — search the company on Google, LinkedIn, and Glassdoor
3. **Check the email domain** — reply only to official company addresses
4. **Report it** — on the job portal, to the company, and to cybercrime.gov.in (India)
5. **Trust your gut** — if it feels too good to be true, it probably is
""")

st.markdown("### 📊 Statistics")
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("""
    <div class="metric-card">
        <h3>Fake postings in dataset</h3>
        <h2>4.8%</h2>
        <p style='color: rgba(255,255,255,0.5); font-size:0.8rem;'>866 of 17,880</p>
    </div>
    """, unsafe_allow_html=True)
with c2:
    st.markdown("""
    <div class="metric-card">
        <h3>Avg. money lost / victim</h3>
        <h2>₹15K+</h2>
        <p style='color: rgba(255,255,255,0.5); font-size:0.8rem;'>India, 2023</p>
    </div>
    """, unsafe_allow_html=True)
with c3:
    st.markdown("""
    <div class="metric-card">
        <h3>Detected by our model</h3>
        <h2>97.9%</h2>
        <p style='color: rgba(255,255,255,0.5); font-size:0.8rem;'>Accuracy on test set</p>
    </div>
    """, unsafe_allow_html=True)

footer()