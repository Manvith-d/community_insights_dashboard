
# Community Insights Dashboard — Child Welfare & Education

An interactive Streamlit dashboard for NGOs to explore **beneficiaries, attendance, donations, and outcomes** across programs and regions.
Includes **automated insights**: uses OpenAI if an API key is available, otherwise a **heuristic** narrative is generated.

---

## Features
- Upload/Filter data by **Year**, **Region**, **Program**
- KPIs: **Total beneficiaries**, **Avg attendance**, **Avg satisfaction**, **Donations vs Cost**
- Visuals: **Yearly trend**, **Region comparison**, **Program mix**, **Attendance vs Dropout**
- **Automated insights** (OpenAI GPT-4 if key present; heuristic fallback otherwise)

---

## Quickstart
```bash
git clone https://github.com/<your-username>/community_insights_dashboard.git
cd community_insights_dashboard
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Optional: enable OpenAI-generated insights
# Add your key either as env var or Streamlit secret
export OPENAI_API_KEY="sk-proj-..."
# or put it in .streamlit/secrets.toml as OPENAI_API_KEY

streamlit run app.py
```
---

## 🖼️ Dashboard Preview

### 1️⃣ KPI Overview + Filters
![KPI Overview and Filters](assets/screenshots/kpis_overview.png)

### 2️⃣ Program Mix + Attendance vs Dropout
![Program Mix and Attendance vs Dropout](assets/screenshots/program_mix_attendance_dropout.png)

### 3️⃣ Yearly Trend + Regional Donations
![Yearly Trend and Regional Donations](assets/screenshots/trend_beneficiaries_donations.png)

### 4️⃣ Automated Insights Section
![Automated Insights](assets/screenshots/automated_insights.png)

---

## Sample Data
A realistic sample file is included at `assets/sample_data/community_data.csv` (2021–2024, 5 regions, 5 programs).

---

## Tech Stack
- Streamlit, Pandas, Plotly
- Optional: OpenAI (`gpt-4o-mini`) for AI narratives
- Python 3.9+

## License
MIT
