
import pandas as pd

def kpi_summary(df: pd.DataFrame) -> dict:
    if df.empty:
        return {
            "beneficiaries": 0,
            "avg_attendance": 0.0,
            "avg_satisfaction": 0.0,
            "donations": 0.0,
            "cost": 0.0,
        }
    return {
        "beneficiaries": int(df["Beneficiaries"].sum()),
        "avg_attendance": round(df["AttendanceRate"].mean(), 2),
        "avg_satisfaction": round(df["SatisfactionOutOf5"].mean(), 2),
        "donations": round(df["DonationsUSD"].sum(), 2),
        "cost": round(df["ProgramCostUSD"].sum(), 2),
    }

def top_regions(df: pd.DataFrame, metric: str, n: int = 5):
    if df.empty or metric not in df.columns:
        return []
    agg = df.groupby("Region")[metric].sum().sort_values(ascending=False)
    return list(agg.head(n).items())

def year_over_year(df: pd.DataFrame, metric: str):
    if df.empty or metric not in df.columns:
        return []
    agg = df.groupby("Year")[metric].sum().sort_values()
    return list(agg.items())

def heuristic_insights(df: pd.DataFrame) -> str:
    if df.empty:
        return "No data available to generate insights."
    kpis = kpi_summary(df)
    yoy_beneficiaries = year_over_year(df, "Beneficiaries")
    yoy_donations = year_over_year(df, "DonationsUSD")
    top_regions_b = top_regions(df, "Beneficiaries", 3)
    top_regions_d = top_regions(df, "DonationsUSD", 3)

    def growth(items):
        if len(items) < 2:
            return 0.0
        first, last = items[0][1], items[-1][1]
        if first == 0:
            return 0.0
        return round(100 * (last - first) / first, 1)

    g_b = growth(yoy_beneficiaries)
    g_d = growth(yoy_donations)

    lines = []
    lines.append(f"Total beneficiaries across the selected scope: {kpis['beneficiaries']:,}.")
    lines.append(f"Average attendance rate: {kpis['avg_attendance']}%. Average satisfaction: {kpis['avg_satisfaction']}/5.")
    lines.append(f"Total donations: ${kpis['donations']:,}. Total cost: ${kpis['cost']:,}.")
    if g_b != 0:
        lines.append(f"Beneficiaries changed by {g_b}% from {yoy_beneficiaries[0][0]} to {yoy_beneficiaries[-1][0]}.")
    if g_d != 0:
        lines.append(f"Donations changed by {g_d}% over the same period.")
    if top_regions_b:
        b_str = ", ".join([f"{r} ({v:,})" for r, v in top_regions_b])
        lines.append(f"Top regions by beneficiaries: {b_str}.")
    if top_regions_d:
        d_str = ", ".join([f"{r} (${v:,.0f})" for r, v in top_regions_d])
        lines.append(f"Top regions by donations: {d_str}.")
    return " ".join(lines)
