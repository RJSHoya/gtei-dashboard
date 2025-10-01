# filename: gtei_dashboard.py

import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Global Tech Expansion Dashboard", layout="wide")

# ---------------------------
# HEADER
# ---------------------------
st.title("🌍 Global Tech Expansion Initiative (GTEI)")
st.subheader("ExploreSolution Project Dashboard")

st.markdown("""
**Project Manager:** Sarah Chen, PMP  
**Timeline:** 18 months (originally 12)  
**Budget:** $4.8M (originally $3.2M)  
**Status:** 🔴 At Risk
""")

# ---------------------------
# KPIs
# ---------------------------
st.header("📊 Key Performance Indicators (KPIs)")

kpi_data = {
    "KPI": ["Timeline Adherence", "Budget Adherence", "Staffing", "Stakeholder Satisfaction", "Client Acquisition"],
    "Target": ["On schedule", "$3.2M", "35 hires", "≥ 4.0/5", "3 clients"],
    "Current": ["6 months delay", "$4.8M (50% over)", "24 hires", "2.8/5", "0 secured"],
    "Status": ["🔴", "🔴", "🟠", "🔴", "🔴"]
}

st.dataframe(pd.DataFrame(kpi_data))

# ---------------------------
# Earned Value Metrics
# ---------------------------
st.header("💵 Earned Value Metrics")
ev_data = {
    "Metric": ["CPI", "SPI", "EAC", "VAC"],
    "Formula": ["EV ÷ AC", "EV ÷ PV", "BAC ÷ CPI", "BAC – EAC"],
    "Value": ["0.82", "0.77", "$5.85M", "- $2.65M"],
    "Interpretation": ["Over budget", "Behind schedule", "Likely total cost", "Budget shortfall"]
}
st.table(pd.DataFrame(ev_data))

# ---------------------------
# Change Request Tracker
# ---------------------------
st.header("📝 Change Request Tracker")
cr_data = {
    "Change #": ["CR-01", "CR-02", "CR-03", "CR-04"],
    "Description": ["Add mobile apps", "Add Thailand", "Add Indonesian support", "Direct sales team"],
    "Approval Method": ["Verbal (CEO)", "Bypassed CCB", "Email (CTO)", "Verbal (Exec)"],
    "Impact": ["Timeline + cost ↑", "Timeline ↑", "Resources strained", "Staffing + cost ↑"],
    "Status": ["Implemented", "Implemented", "Implemented", "Implemented"]
}
st.dataframe(pd.DataFrame(cr_data))

# ---------------------------
# Resource Allocation
# ---------------------------
st.header("👥 Resource Allocation")
allocation = pd.DataFrame({
    "Team": ["Development", "Sales", "Marketing", "Support"],
    "Planned": [50, 20, 15, 15],
    "Actual": [70, 5, 15, 10]
})
fig = px.bar(allocation, x="Team", y=["Planned", "Actual"], barmode="group", title="Planned vs Actual Resource Allocation")
st.plotly_chart(fig, use_container_width=True)

# ---------------------------
# Risk Summary
# ---------------------------
st.header("⚠️ Risk Summary")
risk_data = {
    "Risk": ["Scope creep", "Staff burnout", "Budget overruns", "Client delays", "Multi-country complexity"],
    "Probability": ["High", "High", "High", "High", "Medium"],
    "Impact": ["High", "High", "High", "High", "Medium"],
    "Status": ["🔴", "🔴", "🔴", "🔴", "🟠"]
}
st.dataframe(pd.DataFrame(risk_data))

# ---------------------------
# Team Performance
# ---------------------------
st.header("👩‍💻 Team Performance")
morale_data = pd.DataFrame({
    "Month": list(range(1, 13)),
    "Morale Score": [4.1, 4.0, 3.9, 3.8, 3.6, 3.5, 3.2, 3.0, 2.9, 2.7, 2.6, 2.6]
})
fig2 = px.line(morale_data, x="Month", y="Morale Score", title="Team Morale Over Time")
st.plotly_chart(fig2, use_container_width=True)

# ---------------------------
# Communication Effectiveness
# ---------------------------
st.header("📡 Communication Effectiveness")
st.metric("Communication Score", "2.5 / 5", "-1.5 from baseline")
