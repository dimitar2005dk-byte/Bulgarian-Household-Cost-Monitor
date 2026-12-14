import textwrap
import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title="Home costs", page_icon="🏠", layout="wide")

# ---------- formulas ----------
def monthly_payment(loan, years, annual_rate):
    months = int(years * 12)
    if loan <= 0:
        return 0.0
    if annual_rate == 0:
        return loan / months
    monthly_rate = annual_rate / 100 / 12
    return loan * monthly_rate / (1 - (1 + monthly_rate) ** -months)

def notary_fee(interest_eur):
    bgn = interest_eur * 1.95583
    if bgn <= 100:
        fee = 30
    elif bgn <= 1000:
        fee = 30 + (bgn - 100) * 0.015
    elif bgn <= 10000:
        fee = 43.50 + (bgn - 1000) * 0.013
    elif bgn <= 50000:
        fee = 160.50 + (bgn - 10000) * 0.008
    elif bgn <= 100000:
        fee = 480.50 + (bgn - 50000) * 0.005
    elif bgn <= 500000:
        fee = 730.50 + (bgn - 100000) * 0.002
    else:
        fee = 1530.50 + (bgn - 500000) * 0.001
    fee = min(fee, 6000)
    return fee / 1.95583

def wrap(text, width=48):
    return "<br>".join(textwrap.wrap(text, width))

# ---------- header ----------
st.title("🏠 How much will I pay for a home?")
st.write("Buying a home costs more than its price. Enter the property, the loan and your income to see what you pay on the day of the deal, every month and every year.")
st.caption("Hover over the (?) icons and over the charts for plain-language explanations. Values marked as example can be changed in the sidebar.")

# ---------- inputs (sidebar) ----------
with st.sidebar:
    st.header("Your numbers")
    st.caption("Change any value and all results update instantly.")

    st.subheader("🏷️ The property")
    price = st.number_input("Property price (€)", value=125000, step=1000, min_value=0,
        help="The price written in the sale contract (what you agree to pay the seller).")
    tax_value = st.number_input("Tax assessment value (€)", value=80000, step=1000, min_value=0,
        help="The value the municipality records for the property (it appears on the tax assessment document). Taxes and fees are calculated on the higher of this and the price. This rule is still to be verified in the law.")
    broker_rate = st.number_input("Broker fee (%)", value=3.0, step=0.1, min_value=0.0,
        help="The agent's commission as a share of the price. It is market practice, not set by law, so you can negotiate it or set 0 if there is no broker.")

    st.subheader("🏦 The loan")
    down_payment = st.number_input("Down payment (€)", value=25000, step=1000, min_value=0,
        help="Your own money paid at the start. The bank lends the rest (price minus down payment).")
    years = st.number_input("Loan term (years)", value=25, step=1, min_value=1, max_value=40,
        help="How many years you repay the loan. A longer term means a lower monthly payment but more interest in total.")
    rate = st.number_input("Interest rate (% per year)", value=2.43, step=0.01, min_value=0.0,
        help="The yearly price of the loan. The default (2.43%) is the Bulgarian National Bank average for new housing loans in October 2026. Most new loans have a variable rate, so it can change.")

    st.subheader("🧾 Taxes")
    tax_rate = st.number_input("Acquisition tax (%), Sofia", value=3.0, step=0.1, min_value=0.0,
        help="A local tax you pay to the municipality when you buy. In Sofia it is 3% (confirmed in Sofia Municipal Council documents). Other cities differ.")

    st.subheader("💶 Running costs")
    st.caption("Example values. Replace them with your own.")
    utilities = st.number_input("Utilities (€/month)", value=150, step=10, min_value=0,
        help="Electricity, water, heating, internet. Example value, not real data yet.")
    building_fee = st.number_input("Building maintenance fee (€/month)", value=20, step=5, min_value=0,
        help="Money paid to the building's owners' association for shared costs such as cleaning, lift, repairs. Example value.")
    property_tax = st.number_input("Property tax (€/year)", value=60, step=10, min_value=0,
        help="Yearly tax on owning the property, set by the municipality. Example value. Sofia rate not confirmed from an official source (blogs say 1.75 to 1.875 per mille).")
    waste_fee = st.number_input("Waste collection fee (€/year)", value=120, step=10, min_value=0,
        help="Yearly municipal fee for garbage collection. Example value. Sofia kept its old method in 2026 according to press reports, but no ordinance was found.")
    insurance = st.number_input("Home insurance (€/year)", value=80, step=10, min_value=0,
        help="Yearly insurance of the property against damage. Example value.")

    st.subheader("👨‍👩‍👧 Your income")
    net_salary = st.number_input("Net monthly income (€)", value=1500, step=50, min_value=1,
        help="Money you actually receive each month after taxes (for a family, add all incomes together). Example value.")

# ---------- calculations ----------
loan = max(price - down_payment, 0)
payment = monthly_payment(loan, years, rate)
months = int(years * 12)

tax_base = max(price, tax_value)
acquisition_tax = tax_base * tax_rate / 100
broker_fee = price * broker_rate / 100
notary = notary_fee(tax_base)
notary_vat = notary * 0.20
registration_fee = max(tax_base * 0.001, 10 / 1.95583)

deal_items = {
    "Down payment": down_payment,
    "Acquisition tax": acquisition_tax,
    "Broker fee": broker_fee,
    "Notary fee": notary,
    "VAT on notary fee (if the notary is VAT-registered)": notary_vat,
    "Registration fee": registration_fee,
}
deal_help = {
    "Down payment": "Your own money paid at the start. It is not a cost: it becomes your share in the property, and the bank lends the rest.",
    "Acquisition tax": "A local tax paid to the municipality when ownership changes. It is calculated on the higher of the price and the tax assessment value.",
    "Broker fee": "The real-estate agent's commission. Market practice, not set by law; can be negotiated or zero.",
    "Notary fee": "Paid to the notary who certifies the sale. The amount is set by an official state tariff and grows with the property value.",
    "VAT on notary fee (if the notary is VAT-registered)": "20% VAT added on top of the notary fee. A Sofia City Court ruling (No. 1430, 2022) confirms that VAT-registered notaries add 20% VAT on top of the tariff fee. Whether your notary is registered is not verified.",
    "Registration fee": "A state fee (0.1% of the value, minimum 10 BGN) for recording you as the new owner in the Property Register.",
}
deal_total = sum(deal_items.values())

monthly_items = {
    "Loan payment": payment,
    "Utilities": utilities,
    "Building maintenance fee": building_fee,
}
monthly_help = {
    "Loan payment": "The equal amount you pay the bank every month: part repays the loan, part is interest.",
    "Utilities": "Electricity, water, heating and internet. Example value.",
    "Building maintenance fee": "Shared costs of the building. Example value.",
}
monthly_total = sum(monthly_items.values())

yearly_items = {
    "Property tax": property_tax,
    "Waste collection fee": waste_fee,
    "Home insurance": insurance,
}
yearly_total = sum(yearly_items.values())

share = monthly_total / net_salary * 100

# ---------- the three numbers ----------
c1, c2, c3, c4 = st.columns(4)
c1.metric("📅 On the day of the deal", f"{deal_total:,.0f} €",
    help="Everything you pay once, at the start: down payment, taxes, fees and broker. Does not include bank fees, mortgage registration and documents needed before the deal.")
c2.metric("🗓️ Every month", f"{monthly_total:,.0f} €",
    help="Loan payment plus utilities and building fee.")
c3.metric("📆 Every year", f"{yearly_total:,.0f} €",
    help="Yearly costs of owning the property: property tax, waste fee and insurance. About " + f"{yearly_total / 12:,.2f} € per month.")
c4.metric("💼 Share of income", f"{share:.1f}%",
    help="Monthly housing cost divided by your net monthly income. Yearly costs are not included.")

if down_payment > price:
    st.warning("The down payment is larger than the price, so no loan is needed.")

# ---------- charts ----------
colors = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17"]
tab1, tab2, tab3 = st.tabs(["📅 Day of the deal", "🗓️ Every month", "📉 Loan balance"])

with tab1:
    chart_items = {k: v for k, v in deal_items.items() if k != "Down payment"}
    names = list(chart_items.keys())
    fig = go.Figure(go.Bar(
        x=list(chart_items.values()), y=names, orientation="h",
        marker_color=colors[0],
        customdata=[wrap(deal_help[n]) for n in names],
        hovertemplate="<b>%{y}</b><br>%{x:,.2f} €<br><br>%{customdata}<extra></extra>",
    ))
    fig.update_layout(height=380, margin=dict(l=0, r=0, t=10, b=0),
                      yaxis=dict(autorange="reversed"), xaxis_title="€")
    st.plotly_chart(fig, config={"displayModeBar": False})
    st.caption("The down payment is left out of this chart because it is your own money, not a cost, and it would hide the small fees. Hover over a bar to see what the item means. Bank fees, mortgage registration and pre-deal documents are not included yet.")

with tab2:
    names = list(monthly_items.keys())
    fig = go.Figure(go.Pie(
        labels=names, values=list(monthly_items.values()), hole=0.5,
        marker=dict(colors=colors[:len(names)], line=dict(color="#ffffff", width=2)),
        customdata=[wrap(monthly_help[n]) for n in names],
        hovertemplate="<b>%{label}</b><br>%{value:,.2f} € per month (%{percent})<br><br>%{customdata}<extra></extra>",
    ))
    fig.update_layout(height=380, margin=dict(l=0, r=0, t=10, b=0))
    st.plotly_chart(fig, config={"displayModeBar": False})
    st.caption("Hover over a slice to see what it covers. Utilities and building fee are example values.")

with tab3:
    r = rate / 100 / 12
    balance, b = [loan], loan
    for m in range(1, months + 1):
        b = b * (1 + r) - payment
        balance.append(max(b, 0))
    year_axis = [m / 12 for m in range(months + 1)]
    fig = go.Figure(go.Scatter(
        x=year_axis, y=balance, mode="lines", fill="tozeroy", line=dict(color=colors[0]),
        hovertemplate="After %{x:.1f} years you still owe <b>%{y:,.0f} €</b> to the bank<extra></extra>",
    ))
    fig.update_layout(height=380, margin=dict(l=0, r=0, t=10, b=0),
                      xaxis_title="Years", yaxis_title="Still owed (€)")
    st.plotly_chart(fig, config={"displayModeBar": False})
    total_paid = payment * months
    st.write(f"Over {years} years you repay **{total_paid:,.0f} €** in total, of which **{max(total_paid - loan, 0):,.0f} €** is interest (the price of borrowing).")
    st.caption("This assumes the interest rate stays the same for the whole term. Most new Bulgarian housing loans have a variable rate, so the real payment can change.")
