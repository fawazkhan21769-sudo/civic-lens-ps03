# app.py
import streamlit as st
from scripts.rule_analyzer import analyse_text_rules
from model import DisinformationClassifier

# 1. Page Configuration
st.set_page_config(
    page_title="Disinformation Detection Dashboard", 
    page_icon="🛡️", 
    layout="wide"
)

# 2. Header Section
st.title("🛡️ Public Disinformation Detection System")
st.caption("Bihar Cyber Hackathon 2026 | PS-03: Social Media Coordinated Disinformation Detection System")
st.write("Analyze public posts, rumors, and news items to detect disinformation and suspicious social media activity.")

st.divider()

# 3. User Input Box
user_input = st.text_area(
    "Enter Text / Social Media Post Content:", 
    height=120, 
    placeholder="Paste headline, WhatsApp forward, or tweet here..."
)

col1, col2 = st.columns([1, 4])
with col1:
    analyze_btn = st.button("🔍 Analyze Content", use_container_width=True)

# 4. Analysis & Execution Logic
if analyze_btn and user_input.strip():
    # Execute Rule Engine
    rule_res = analyse_text_rules(user_input)
    
    # Execute AI ML Classifier
    clf = DisinformationClassifier()
    ai_res = clf.predict(user_input)

    # Hybrid Score Calculation (40% Rules + 60% Machine Learning)
    final_risk = round((rule_res['text_rule_risk'] * 0.4) + (ai_res['ai_disinfo_probability'] * 0.6), 1)

    st.divider()
    st.subheader("📊 Analysis Results")

    # Metrics Display
    m1, m2, m3 = st.columns(3)
    m1.metric("Hybrid Disinfo Risk Score", f"{final_risk}%")
    m2.metric("Rule Risk Score", f"{rule_res['text_rule_risk']}%")
    m3.metric("AI Confidence Score", f"{ai_res['ai_disinfo_probability']}%")

    # Visual Alert Box
    if final_risk >= 50:
        st.error(f"⚠️ **HIGH RISK DETECTED** ({final_risk}%) — High probability of Disinformation/Fake News.")
    elif final_risk >= 25:
        st.warning(f"⚡ **MODERATE RISK** ({final_risk}%) — Suspicious text markers or unverified claims found.")
    else:
        st.success(f"✅ **LOW RISK** ({final_risk}%) — Likely genuine news or standard public post.")

    # Flag Details
    st.markdown("#### Identified Flags & Rule Triggers")
    if rule_res['reason']:
        for item in rule_res['reason']:
            st.write(f"- 🚩 {item}")
    else:
        st.write("• No rule-based red flags detected.")

elif analyze_btn:
    st.warning("Please enter or paste text to analyze.")