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

HELP = {
    "Rent": "Monthly rent you pay. Leave 0 if you own your home.",
    "Electricity, heating and water": "Electricity, heating, gas and water bills. Do not include rent here.",
    "Food and drinks": "Groceries and non-alcoholic drinks for the household.",
    "Restaurants and cafes": "Eating out, cafes, canteens and hotels.",
    "Transport": "Fuel, public transport, car costs, taxis and tickets.",
    "Health": "Doctors, medicines, dental care and health products.",
    "Clothing and shoes": "Clothes, shoes and their repair.",
    "Phone and internet": "Mobile phone, landline and internet.",
    "Leisure and culture": "Sport, cinema, books, hobbies, streaming, pets. Holidays go in the next field.",
    "Holidays": "Package holidays: a trip with transport and accommodation sold together.",
    "Education": "School, university, courses and tutoring.",
    "Home goods and furniture": "Furniture, appliances, household items and routine home repairs.",
    "Alcohol and tobacco": "Alcohol, cigarettes and tobacco.",
    "Other": "Insurance, personal care, bank fees and other services.",
}

import pandas as pd

nsi = pd.read_csv("data/nsi_average_2025.csv").set_index("field")
BUDGET_FIELDS = ["Loan payment", "Savings", "Taxes and social contributions"]


def fill_average():
    for name in list(PRICE_ITEMS) + BUDGET_FIELDS:
        lev = nsi.loc[name.replace(",", ""), "lev_per_person_year"]
        st.session_state["in_" + name] = float(round(lev / 1.95583 / 12 * people))


st.sidebar.button("Fill with average values", on_click=fill_average)
st.sidebar.caption("Average per person from NSI (2025), multiplied by the number of people. Several matches are unverified, see SOURCES.md. Housing costs are overstated for larger families.")

st.subheader("A. Spending with a price (goes into the index)")
amounts = {}
cols = st.columns(3)
for i, item in enumerate(PRICE_ITEMS):
    with cols[i % 3]:
        amounts[item] = st.number_input(item + " (EUR per month)", min_value=0.0, step=10.0, help=HELP[item], key="in_" + item)

st.subheader("B. Budget items (not prices, outside the index)")
loan = st.number_input("Loan payment (EUR per month)", min_value=0.0, step=10.0, key="in_Loan payment", help="Monthly loan or mortgage payment. It is not part of the index, because loan payments are not prices in the consumer price index.")
savings = st.number_input("Savings (EUR per month)", min_value=0.0, step=10.0, key="in_Savings", help="Money you put aside each month. It is not part of the index.")
taxes = st.number_input("Taxes and social contributions (EUR per month)", min_value=0.0, step=10.0, key="in_Taxes and social contributions", help="Income tax and social contributions paid each month. They are not part of the index.")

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


with st.expander("How this index is calculated, and its limits"):
    st.write(
        "Each field in section A is matched with an official Eurostat HICP price series. "
        "Your family's index is a weighted average of these series, where the weights are "
        "your own spending shares. Section B (loan, savings, taxes) is not a price, "
        "so it is left out of the index."
    )
    st.dataframe(pd.DataFrame({
        "Field": list(PRICE_ITEMS),
        "Eurostat series": list(PRICE_ITEMS.values()),
    }), hide_index=True)
    st.markdown(
        "- The shares are fixed: your **current** spending is applied to all years. "
        "The official index changes its weights every year, so the comparison is fair but not identical in method.\n"
        "- *Electricity, heating and water* uses the wider housing group (CP04), which also includes rent. This is an approximation.\n"
        "- *Other* uses miscellaneous goods and services (CP12). This is an assumption.\n"
        "- Data is read from the Eurostat API (2015-2025). Health (all years) and the 2015 and 2025 values of all other series were checked against the Eurostat API on 2026-12-14; the years 2016-2024 of the other series are **unverified**.\n- The average values button uses NSI 2025 figures per person (see SOURCES.md). Several matches are **unverified**, and housing is overstated for larger families.\n"
        "- The health series falls in 2025 in Eurostat's data. The reason is not known."
    )
