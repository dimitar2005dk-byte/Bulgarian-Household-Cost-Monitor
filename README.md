# Bulgarian Household Cost Monitor

A Streamlit app that shows what a home really costs a Bulgarian household: not only the price, but taxes, fees, the loan and the running costs, as a share of net income.

Work in progress. Page 1 and Page 3 are working.

## Page 1: How much will I pay for a home?

You enter the property price, tax assessment, loan, and your net income. The app shows three numbers:

- On the day of the deal (taxes, notary, registration, broker, down payment)
- Every month (loan payment, utilities, building fee)
- Every year (property tax, waste fee, insurance)

It also shows what share of your net income the monthly costs take, with charts that explain each item when you hover over them.

## Where the numbers come from

All numbers come from data and formulas, not from AI. Every rate has a status (confirmed, partly confirmed, unverified) and a source in SOURCES.md. Values marked as example are placeholders that you can change in the sidebar.

## Run locally

    pip install -r requirements.txt
    python3 -m streamlit run housing_app.py

## Roadmap

- Wages and income (National Statistical Institute data)
- Inflation and house price trends
- A personal price index for a family, compared with official inflation (Page 3, working; data status in SOURCES.md)

## Tools

Python, Streamlit, Plotly.
