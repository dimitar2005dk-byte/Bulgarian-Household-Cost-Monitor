from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Wages and prices", page_icon="📈", layout="wide")

st.title("📈 Do wages keep up with home prices?")
st.write("Do Bulgarian wages grow as fast as home prices? Three charts compare wages, home prices and housing costs from 2015 to 2025.")
st.caption("Data: Eurostat. Hover over a chart for a plain-language explanation.")

csv_path = Path(__file__).parent.parent / "wages_prices.csv"
data = pd.read_csv(csv_path)

table = data.pivot(index="year", columns="indicator", values="value")
house = table["House price index"]
earnings = table["Net annual earnings"]

# Eurostat changed its method in 2024, so only 2015-2023 can be compared.
comparable = earnings[earnings.index <= 2023]
earnings_index = comparable / comparable.loc[2015] * 100

fig = go.Figure()
fig.add_trace(go.Scatter(
    x=house.index, y=house, name="Home prices",
    mode="lines+markers", customdata=house - 100,
    hovertemplate=(
        "In %{x}, home prices were at %{y:.0f} (2015 = 100). "
        "That is %{customdata:.0f}% above 2015.<extra></extra>"
    ),
))
fig.add_trace(go.Scatter(
    x=earnings_index.index, y=earnings_index, name="Net earnings",
    mode="lines+markers", customdata=earnings_index - 100,
    hovertemplate=(
        "In %{x}, net earnings were at %{y:.0f} (2015 = 100). "
        "That is %{customdata:.0f}% above 2015.<extra></extra>"
    ),
))
fig.update_traces(selector=dict(name="Home prices"), line=dict(color="#257de0", width=3), marker=dict(color="#257de0"))
fig.update_traces(selector=dict(name="Net earnings"), line=dict(color="#f47230", width=3), marker=dict(color="#f47230"))
fig.update_layout(yaxis_title="Index (2015 = 100)", xaxis_title="Year", legend=dict(orientation="h", y=1.1, x=0))

st.plotly_chart(fig, config={"displayModeBar": False})
st.caption(
    "Earnings stop at 2023 on this chart. From 2024 Eurostat uses a new method, "
    "so later values cannot be compared with earlier years."
)

st.subheader("What a worker takes home in a year")

fig2 = go.Figure()
fig2.add_trace(go.Scatter(
    x=earnings.index, y=earnings, name="Net annual earnings",
    mode="lines+markers",
    hovertemplate=(
        "In %{x}, a single person on the average wage kept "
        "%{y:,.0f} EUR a year after tax and social contributions.<extra></extra>"
    ),
))
fig2.add_vline(
    x=2023.5, line_dash="dash", line_color="#8a94a6",
    annotation_text="Eurostat changed its method", annotation_position="top left",
)
fig2.update_traces(line=dict(color="#f47230", width=3), marker=dict(color="#f47230"))
fig2.update_layout(yaxis_title="EUR per year", xaxis_title="Year")

st.plotly_chart(fig2, config={"displayModeBar": False})
st.caption(
    "Single person without children, earning the average wage. "
    "The dashed line marks the break in the series (Eurostat flag b)."
)

st.subheader("Do housing costs rise faster than prices in general?")

general = table["HICP all items"]
housing = table["HICP housing and utilities"]

fig3 = go.Figure()
fig3.add_trace(go.Bar(
    x=general.index, y=general, name="All prices",
    customdata=housing,
    hovertemplate=(
        "In %{x}, prices overall rose %{y:.1f}% on average. "
        "Housing, water, electricity and gas rose %{customdata:.1f}%.<extra></extra>"
    ),
))
fig3.add_trace(go.Bar(
    x=housing.index, y=housing, name="Housing, water, electricity, gas",
    customdata=general,
    hovertemplate=(
        "In %{x}, housing, water, electricity and gas rose %{y:.1f}% on average. "
        "Prices overall rose %{customdata:.1f}%.<extra></extra>"
    ),
))
fig3.update_traces(selector=dict(name="All prices"), marker_color="#257de0")
fig3.update_traces(selector=dict(name="Housing, water, electricity, gas"), marker_color="#f47230")
fig3.update_layout(barmode="group", bargap=0.25, legend=dict(orientation="h", y=1.1, x=0), yaxis_title="Annual change (%)", xaxis_title="Year")

st.plotly_chart(fig3, config={"displayModeBar": False})
st.caption(
    "Source: Eurostat HICP, annual average rate of change. The housing group covers "
    "rent, utilities and fuels. It does not include the price of buying a home."
)

with st.expander("Show the data"):
    st.dataframe(data)
