from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Income and prices", layout="wide")

st.title("📈 Do wages keep up with home prices?")
st.caption("Bulgarian Household Cost Monitor · Page 2 · Data: Eurostat. Hover over the chart for plain-language explanations.")

csv_path = Path(__file__).parent.parent / "wages_prices.csv"
data = pd.read_csv(csv_path)

table = data.pivot(index="year", columns="indicator", values="value")
house = table["House price index"]
earnings = table["Net annual earnings"]
earnings_index = earnings / earnings.loc[2015] * 100

fig = go.Figure()
fig.add_trace(go.Scatter(
    x=table.index, y=house, name="Home prices",
    mode="lines+markers",
    hovertemplate="In %{x}, home prices were at %{y:.0f} (2015 = 100). That means they rose %{customdata:.0f}% since 2015.<extra></extra>",
    customdata=house - 100,
))
fig.add_trace(go.Scatter(
    x=table.index, y=earnings_index, name="Net earnings",
    mode="lines+markers",
    hovertemplate="In %{x}, net earnings were at %{y:.0f} (2015 = 100). That means they rose %{customdata:.0f}% since 2015.<extra></extra>",
    customdata=earnings_index - 100,
))
fig.update_layout(
    yaxis_title="Index (2015 = 100)",
    xaxis_title="Year",
    hovermode="closest",
)

st.plotly_chart(fig)
st.caption("The 2024 and 2025 earnings values are missing on purpose: the retrieved figures looked wrong and are still to be checked.")

with st.expander("Show the data"):
    st.dataframe(data)
