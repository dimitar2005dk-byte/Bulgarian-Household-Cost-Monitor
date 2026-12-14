import streamlit as st

st.set_page_config(page_title="Family price index", layout="wide")

st.title("Is my family's inflation different from the official one?")
st.caption("Enter your family's monthly spending in euro. Leave a field at 0 if it does not apply.")

people = st.sidebar.slider("Number of people in the family", 1, 5, 2)
st.sidebar.write("Family of", people)

# Each field is matched with a Eurostat HICP series
PRICE_ITEMS = {
    "Rent": "CP041",
    "Electricity, heating and water": "CP04",
    "Food and drinks": "CP01",
    "Restaurants and cafes": "CP11",
    "Transport": "CP07",
    "Health": "CP06",
    "Clothing and shoes": "CP03",
    "Phone and internet": "CP08",
    "Leisure and culture": "CP09",
    "Holidays": "CP096",
    "Education": "CP10",
    "Home goods and furniture": "CP05",
    "Alcohol and tobacco": "CP02",
    "Other": "CP12",
}

st.subheader("A. Spending with a price (goes into the index)")
amounts = {}
cols = st.columns(3)
for i, item in enumerate(PRICE_ITEMS):
    with cols[i % 3]:
        amounts[item] = st.number_input(item + " (EUR per month)", min_value=0.0, value=0.0, step=10.0)

st.subheader("B. Budget items (not prices, outside the index)")
loan = st.number_input("Loan payment (EUR per month)", min_value=0.0, value=0.0, step=10.0)
savings = st.number_input("Savings (EUR per month)", min_value=0.0, value=0.0, step=10.0)
taxes = st.number_input("Taxes and social contributions (EUR per month)", min_value=0.0, value=0.0, step=10.0)

total_a = sum(amounts.values())
st.metric("Spending with a price (A), per month", f"{total_a:,.0f} EUR")
st.metric("Total with budget items (A + B), per month", f"{total_a + loan + savings + taxes:,.0f} EUR")


import pandas as pd

data = pd.read_csv("data/basket_data.csv")
table = data.pivot(index="year", columns="indicator", values="value")

if total_a > 0:
    shares = {item: amounts[item] / total_a for item in PRICE_ITEMS}
    personal = pd.Series(0.0, index=table.index)
    for item, code in PRICE_ITEMS.items():
        series = table["HICP_" + code]
        personal = personal + shares[item] * series / series.loc[2015] * 100
    official = table["HICP_CP00"] / table.loc[2015, "HICP_CP00"] * 100
    result = pd.DataFrame({"My family": personal, "Official (all items)": official})
    st.subheader("Result: price index, 2015 = 100")
    st.dataframe(result.round(1))
else:
    st.info("Enter some spending in section A to see your family's index.")


import plotly.graph_objects as go

if total_a > 0:
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=result.index, y=result["My family"],
        name="My family", mode="lines+markers",
    ))
    fig.add_trace(go.Scatter(
        x=result.index, y=result["Official (all items)"],
        name="Official (all items)", mode="lines+markers",
        line=dict(dash="dash"),
    ))
    fig.update_layout(
        yaxis_title="Index (2015 = 100)",
        xaxis_title="Year",
        hovermode="x unified",
    )
    st.plotly_chart(fig)
    st.caption(
        "Source: Eurostat HICP, annual average index, Bulgaria. "
        "Your family's index uses your current spending shares for all years."
    )
