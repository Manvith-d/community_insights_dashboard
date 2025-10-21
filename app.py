
import os
import pandas as pd
import streamlit as st
from openai import OpenAI

from utils.metrics import kpi_summary, heuristic_insights
from utils.charts import line_trend, bar_compare, pie_share

APP_TITLE = "Community Insights Dashboard — Child Welfare & Education"
APP_SUBTITLE = "Interactive analytics for NGO programs (beneficiaries, attendance, donations, and outcomes)."

st.set_page_config(page_title="Community Insights Dashboard", page_icon="📊", layout="wide")
st.title(APP_TITLE)
st.caption(APP_SUBTITLE)

@st.cache_resource
def get_openai_client():
    api_key = st.secrets.get("OPENAI_API_KEY", os.getenv("OPENAI_API_KEY", ""))
    if not api_key:
        return None
    try:
        return OpenAI(api_key=api_key)
    except Exception:
        return None

def ai_narrative(df: pd.DataFrame) -> str:
    client = get_openai_client()
    if client is None or df.empty:
        return heuristic_insights(df)

    prompt = f"""
You are a data analyst for a children's education NGO. Write a crisp, executive-level narrative (120-180 words) explaining impact trends from 2021-2024 based on:
- total beneficiaries (sum),
- average attendance rate,
- donations vs program costs,
- top regions and programs.

Keep it factual and non-fluffy. Avoid marketing tone. If a metric appears flat or down, say so neutrally.
"""
    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt.strip()}],
            temperature=0.2,
            max_tokens=220,
        )
        return resp.choices[0].message.content.strip()
    except Exception:
        return heuristic_insights(df)

@st.cache_data
def load_sample():
    return pd.read_csv("assets/sample_data/community_data.csv")

with st.sidebar:
    st.header("Filters")
    df = load_sample()
    years = sorted(df["Year"].unique())
    regions = sorted(df["Region"].unique())
    programs = sorted(df["Program"].unique())

    year_sel = st.multiselect("Year", years, default=years)
    region_sel = st.multiselect("Region", regions, default=regions)
    program_sel = st.multiselect("Program", programs, default=programs)

    df_f = df[df["Year"].isin(year_sel) & df["Region"].isin(region_sel) & df["Program"].isin(program_sel)]

# KPIs
kpis = kpi_summary(df_f)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Beneficiaries", f"{kpis['beneficiaries']:,}")
c2.metric("Avg Attendance", f"{kpis['avg_attendance']}%")
c3.metric("Avg Satisfaction", f"{kpis['avg_satisfaction']}/5")
balance = kpis["donations"] - kpis["cost"]
c4.metric("Donations - Cost", f"${balance:,.0f}", help=f"Donations: ${kpis['donations']:,.0f} | Cost: ${kpis['cost']:,.0f}")

st.divider()

# Charts
col1, col2 = st.columns(2)
with col1:
    st.subheader("Yearly Trend — Beneficiaries")
    fig1 = line_trend(df_f.groupby("Year", as_index=False)["Beneficiaries"].sum(), x="Year", y="Beneficiaries", title="Beneficiaries by Year")
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader("Region Comparison — Donations")
    fig2 = bar_compare(df_f.groupby("Region", as_index=False)["DonationsUSD"].sum(), x="Region", y="DonationsUSD", title="Donations by Region")
    st.plotly_chart(fig2, use_container_width=True)

col3, col4 = st.columns(2)
with col3:
    st.subheader("Program Mix — Beneficiaries Share")
    prog_mix = df_f.groupby("Program", as_index=False)["Beneficiaries"].sum()
    fig3 = pie_share(prog_mix, names="Program", values="Beneficiaries", title="Beneficiaries by Program")
    st.plotly_chart(fig3, use_container_width=True)

with col4:
    st.subheader("Attendance vs. Dropout — Yearly Averages")
    yr = df_f.groupby("Year", as_index=False)[["AttendanceRate","DropoutRate"]].mean().round(2)
    yr_long = yr.melt(id_vars="Year", value_vars=["AttendanceRate","DropoutRate"], var_name="Metric", value_name="Value")
    fig4 = bar_compare(yr_long, x="Year", y="Value", color="Metric", title="Attendance vs Dropout")
    st.plotly_chart(fig4, use_container_width=True)

st.divider()
st.subheader("Automated Insights")
st.write(ai_narrative(df_f))

with st.expander("Data Dictionary"):
    st.markdown("""
- **Year** — reporting year (2021–2024)
- **Region** — program region (North, South, East, West, Central)
- **Program** — intervention type (After-School Tutoring, Nutrition Support, STEM Clubs, Scholarships, Parent Workshops)
- **Beneficiaries** — number of unique participants
- **FemalePercent** — % of beneficiaries who are female
- **AttendanceRate** — average % attendance across activities
- **DropoutRate** — % of participants who discontinued
- **DonationsUSD** — donations received (USD)
- **ProgramCostUSD** — program delivery costs (USD)
- **SatisfactionOutOf5** — average participant satisfaction (1–5)
""")

st.caption("© 2025 Community Insights Dashboard — Child Welfare & Education")
