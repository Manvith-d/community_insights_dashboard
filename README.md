<p align="center"><img src="project-banner.svg" alt="COMMUNITY INSIGHTS: Make program data easier to explore and explain." width="100%"/></p>

<h1 align="center">Community Insights</h1>

<p align="center">Make program data easier to explore and explain.</p>

<p align="center"><code>Python</code> &nbsp; <code>Streamlit</code> &nbsp; <code>Pandas</code> &nbsp; <code>Plotly</code></p>

<p align="center"><a href="#what-it-does">What it does</a> · <a href="#how-it-works">How it works</a> · <a href="#technology">Technology</a> · <a href="#run-locally">Run locally</a> · <a href="#explore-the-implementation">Explore the implementation</a></p>

<table><tr><td width="33%" valign="top"><h3>Impact at a glance</h3><p>Beneficiaries, attendance, satisfaction, and funding balance.</p></td><td width="33%" valign="top"><h3>Explore the differences</h3><p>Compare regions, years, and program categories.</p></td><td width="33%" valign="top"><h3>From numbers to narrative</h3><p>Charts and deterministic insights guide interpretation.</p></td></tr></table>

---

An interactive analytics application for child welfare and education programs. Explore beneficiaries, attendance, dropout, donations, program costs, and satisfaction across years, regions, and programs in one Streamlit workspace.

![Dashboard KPI overview](assets/screenshots/kpis_overview.png)

## What it does

- Filters the bundled program dataset by year, region, and intervention.
- Summarizes participation, average attendance, satisfaction, and the donation–cost balance.
- Compares regional donations, beneficiary trends, program mix, and attendance versus dropout.
- Includes deterministic insights and an optional OpenAI narrative integration.

## How it works

![Community Insights workflow](project-workflow.svg)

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

<details><summary><b>Explore the dashboard gallery</b></summary>

![Beneficiary and donation trends](assets/screenshots/trend_beneficiaries_donations.png)

![Program mix and attendance](assets/screenshots/program_mix_attendance_dropout.png)

</details>

This is a portfolio demonstration using the bundled dataset. Totals can combine records across reporting periods; they should not be interpreted as independently audited, deduplicated organization-wide impact.

---
Explore more work in [Manvith Reddy Dalli’s portfolio](https://manvith-d.github.io/portfolio/) · [LinkedIn](https://www.linkedin.com/in/manvith-reddy-dalli-38a06a257)
