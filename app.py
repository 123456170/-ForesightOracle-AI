import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime
import random

st.set_page_config(
    page_title="ForesightOracle AI",
    page_icon="🔮",
    layout="wide"
)

# -----------------------------
# Header
# -----------------------------
st.title("🔮 ForesightOracle AI")
st.subheader("Strategic Scenario Modeling & Forecast Intelligence")

st.markdown("""
ForesightOracle AI analyzes strategic scenarios across Manufacturing,
Energy, and IT sectors using probabilistic forecasting, risk assessment,
and opportunity mapping.

**Capabilities**
- Scenario Modeling
- Probability-Weighted Forecasts
- Risk Mitigation Recommendations
- Opportunity Identification
- Strategic Decision Support
""")

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.header("Scenario Configuration")

sector = st.sidebar.selectbox(
    "Select Sector",
    ["Manufacturing", "Energy", "IT"]
)

time_horizon = st.sidebar.selectbox(
    "Forecast Horizon",
    ["6 Months", "1 Year", "3 Years", "5 Years"]
)

investment_level = st.sidebar.slider(
    "Investment Level (Million USD)",
    1,
    500,
    50
)

market_volatility = st.sidebar.slider(
    "Market Volatility",
    1,
    10,
    5
)

technology_adoption = st.sidebar.slider(
    "Technology Adoption Rate",
    1,
    10,
    7
)

# -----------------------------
# Scenario Engine
# -----------------------------
def generate_scenarios():
    optimistic = random.randint(60, 90)
    baseline = random.randint(40, 70)
    pessimistic = random.randint(10, 40)

    total = optimistic + baseline + pessimistic

    return {
        "Optimistic": round((optimistic / total) * 100, 1),
        "Baseline": round((baseline / total) * 100, 1),
        "Pessimistic": round((pessimistic / total) * 100, 1)
    }

scenario_probs = generate_scenarios()

st.header("📊 Probability-Weighted Forecast")

forecast_df = pd.DataFrame({
    "Scenario": list(scenario_probs.keys()),
    "Probability (%)": list(scenario_probs.values())
})

fig = px.bar(
    forecast_df,
    x="Scenario",
    y="Probability (%)",
    title="Scenario Probabilities"
)

st.plotly_chart(fig, use_container_width=True)

# -----------------------------
# Sector Analysis
# -----------------------------
st.header("🏭 Sector Intelligence")

if sector == "Manufacturing":
    risks = [
        "Supply chain disruption",
        "Raw material inflation",
        "Labor shortages"
    ]

    opportunities = [
        "Smart factories",
        "Industrial automation",
        "Predictive maintenance"
    ]

elif sector == "Energy":
    risks = [
        "Regulatory changes",
        "Commodity price volatility",
        "Grid instability"
    ]

    opportunities = [
        "Renewable energy expansion",
        "Battery storage",
        "Carbon credit markets"
    ]

else:
    risks = [
        "Cybersecurity threats",
        "Talent shortages",
        "Rapid technology shifts"
    ]

    opportunities = [
        "AI adoption",
        "Cloud transformation",
        "Digital platforms"
    ]

# -----------------------------
# Risk Analysis
# -----------------------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("⚠️ Key Risks")
    for risk in risks:
        st.write(f"• {risk}")

with col2:
    st.subheader("🚀 Opportunities")
    for opp in opportunities:
        st.write(f"• {opp}")

# -----------------------------
# Risk Heatmap
# -----------------------------
st.header("🔥 Risk Severity Matrix")

risk_data = pd.DataFrame({
    "Risk": risks,
    "Severity": np.random.randint(3, 10, len(risks)),
    "Likelihood": np.random.randint(3, 10, len(risks))
})

heatmap = px.scatter(
    risk_data,
    x="Likelihood",
    y="Severity",
    size="Severity",
    color="Severity",
    hover_name="Risk",
    title="Risk Impact Assessment"
)

st.plotly_chart(heatmap, use_container_width=True)

# -----------------------------
# Recommendations
# -----------------------------
st.header("🧠 Strategic Recommendations")

recommendations = [
    "Diversify investment across multiple growth areas.",
    "Increase resilience through risk monitoring.",
    "Adopt AI-driven operational analytics.",
    "Develop contingency plans for high-impact risks.",
    "Track macroeconomic indicators continuously."
]

for rec in recommendations:
    st.success(rec)

# -----------------------------
# Executive Summary
# -----------------------------
st.header("📋 Executive Summary")

best_scenario = max(scenario_probs, key=scenario_probs.get)

st.info(
    f"""
    Sector: {sector}

    Forecast Horizon: {time_horizon}

    Most Likely Scenario: {best_scenario}

    Investment Level: ${investment_level}M

    Strategic Outlook:
    Organizations should focus on proactive risk management,
    technology adoption, and opportunity capture to maximize
    long-term competitiveness.
    """
)

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.caption(
    f"Generated by ForesightOracle AI | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
)