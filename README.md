# Community Insights Dashboard

**From program data to a clear picture of community impact.**

An interactive analytics application for child welfare and education programs. Explore beneficiaries, attendance, dropout, donations, program costs, and satisfaction across years, regions, and programs in one Streamlit workspace.

![Dashboard KPI overview](assets/screenshots/kpis_overview.png)

## What it does

- Filters the bundled program dataset by year, region, and intervention.
- Summarizes participation, average attendance, satisfaction, and the donation–cost balance.
- Compares regional donations, beneficiary trends, program mix, and attendance versus dropout.
- Includes deterministic insights and an optional OpenAI narrative integration.

## How it works

```mermaid
flowchart LR
    A[Program CSV] --> B[Year / region / program filters]
    B --> C[Pandas metrics]
    C --> D[Plotly charts]
    C --> E[Heuristic insights]
    D --> F[Streamlit dashboard]
    E --> F
```

## Technology

| Layer | Tools |
| --- | --- |
| Interface | Streamlit |
| Data processing | Python, Pandas |
| Visualization | Plotly |
| Optional narrative | OpenAI API |
| Data | Bundled CSV sample |

## Run locally

```sh
git clone https://github.com/Manvith-d/community_insights_dashboard.git
cd community_insights_dashboard
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

On Windows, activate the environment with `.venv\Scripts\activate`.

The optional integration reads `OPENAI_API_KEY` from Streamlit secrets or the environment. Keep credentials outside version control. The current AI prompt does not pass computed dataset values, so use the charts and deterministic metrics as the quantitative source of truth; data-grounded AI narration is a next improvement.

## Explore the implementation

| Path | Purpose |
| --- | --- |
| `app.py` | Filters, page layout, chart assembly, and narrative integration |
| `utils/metrics.py` | KPI calculations and heuristic insights |
| `utils/charts.py` | Reusable Plotly chart helpers |
| `assets/sample_data/community_data.csv` | Demonstration dataset |
| `assets/screenshots/` | Project interface gallery |

![Beneficiary and donation trends](assets/screenshots/trend_beneficiaries_donations.png)

This is a portfolio demonstration using the bundled dataset. Totals can combine records across reporting periods; they should not be interpreted as independently audited, deduplicated organization-wide impact.

---
Explore more work in [Manvith Reddy Dalli’s portfolio](https://manvith-reddy-dalli.roo7001.chatgpt.site/) · [LinkedIn](https://www.linkedin.com/in/manvith-reddy-dalli-38a06a257)
