
import plotly.express as px

def line_trend(df, x, y, color=None, title="Trend"):
    if df.empty:
        return {}
    fig = px.line(df, x=x, y=y, color=color, markers=True, title=title)
    fig.update_layout(margin=dict(l=10, r=10, t=50, b=10))
    return fig

def bar_compare(df, x, y, color=None, title="Comparison"):
    if df.empty:
        return {}
    fig = px.bar(df, x=x, y=y, color=color, barmode="group", title=title)
    fig.update_layout(margin=dict(l=10, r=10, t=50, b=10))
    return fig

def pie_share(df, names, values, title="Share"):
    if df.empty:
        return {}
    fig = px.pie(df, names=names, values=values, title=title, hole=0.35)
    fig.update_layout(margin=dict(l=10, r=10, t=50, b=10))
    return fig
