# Bulgarian Household Cost Monitor

A Streamlit app that shows what buying a home really costs a Bulgarian household: one number for the day of the deal, one for every month and one for every year, with every line explained in plain language. The long-term goal is a family's personal price index (personal inflation vs. the official one).

**Status: work in progress.** Page 1 (housing costs) is working.

## What page 1 does
- Calculates the monthly loan payment (annuity formula)
- Adds acquisition tax, notary fee, registration fee and broker fee
- Shows monthly and yearly running costs and the share of net income
- Charts with explanations on hover

## Data sources and status
| Item | Source | Status |
|---|---|---|
| Mortgage interest rate | Bulgarian National Bank, interest rate statistics (Oct 2026) | Verified |
| Acquisition tax, Sofia (3%) | Sofia Municipal Council documents | Verified |
| Notary fee scale | Tariff of notary fees (Notary Chamber copy) | Verified |
| Registration fee (0.1%, min. 10 BGN) | Tariff of the Registry Agency | Verified |
| VAT on notary fee, tax base rule, bank fees | - | Unverified |
| Utilities, building fee, property tax, waste fee, insurance, income | - | Placeholder values |

All numbers come from data and formulas, not from AI.

## Run locally
    pip install -r requirements.txt
    streamlit run housing_app.py
