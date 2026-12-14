# Bulgarian Household Cost Monitor

A Streamlit app that shows what a home really costs a Bulgarian household: not only the price, but taxes, fees, the loan and the running costs, as a share of net income.

Live app: https://bulgarian-household-cost-monitor.streamlit.app

Work in progress. Pages 1, 2 and 3 are working.

## Page 1: How much will I pay for a home?

![Page 1: Home costs](screenshots/page1-home-costs.png)

You enter the property price, tax assessment, loan, and your net income. The app shows three numbers:

- On the day of the deal (taxes, notary, registration, broker, down payment)
- Every month (loan payment, utilities, building fee)
- Every year (property tax, waste fee, insurance)

It also shows what share of your net income the monthly costs take, with charts that explain each item when you hover over them.

## Page 2: Do wages keep up with home prices?

![Page 2: Wages and prices](screenshots/page2-wages-and-prices.png)

Three charts for Bulgaria, 2015-2025, from Eurostat: home prices against net wages (2015 = 100), net annual wage in euro, and general inflation against the inflation of housing costs. The wage series changes method in 2024, so the wage index stops at 2023 and the break is marked on the chart.

## Page 3: Is my family's inflation different from the official one?

![Page 3: Family basket, inputs](screenshots/page3-family-basket-inputs.png)

![Page 3: Family basket, chart](screenshots/page3-family-basket-chart.png)

You enter your family's monthly spending by category. The app builds a personal price index (2015 = 100) from the official Eurostat price index of each category and compares it with the official overall inflation. Spending on a loan, savings and taxes is shown separately and is not part of the index. A button fills in average values from NSI household budgets (2024), by household size or by number of children under 18; for other family types you adjust the values by hand.

## Where the numbers come from

All numbers come from data and formulas, not from AI. Every rate has a status (confirmed, partly confirmed, unverified) and a source in SOURCES.md. Values marked as example are placeholders that you can change in the sidebar.

## Run locally

    pip install -r requirements.txt
    python3 -m streamlit run Home_costs.py

## Roadmap

- Wages and income, inflation and house price trends (Page 2, working; Eurostat data, status in SOURCES.md)
- A personal price index for a family, compared with official inflation (Page 3, working; data status in SOURCES.md)

## Tools

Python, Streamlit, Plotly.
