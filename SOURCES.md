# Sources and verification status

Status as of 11 Dec 2026. All numbers in the app come from data and formulas, not from AI.

## Confirmed
- Acquisition tax, Sofia: 3 percent of the higher of price and tax assessment (Local Taxes and Fees Act arts. 46-47; Ministry of Finance, minfin.bg/en/784).
- Registration fee: 0.1 percent (Tariff of the Registry Agency, art. 2).
- Mortgage rate: 2.43 percent, APR 2.80 percent, new housing loans in EUR, October 2026 (Bulgarian National Bank).
- Early repayment: at most 1 percent, only before the 12th instalment (Real Estate Consumer Credit Act, art. 41).
- Down payment: at least 15 percent (max LTV 85 percent), DSTI max 50 percent (BNB measures).
- Average gross wage Q2 2026: 1,444 EUR national, 1,943 EUR Sofia (National Statistical Institute).

## Partly confirmed
- Notary fee: the official scale is in leva; the euro scale (cap 3,068 EUR) comes from a law firm blog and matches a plain conversion at 1.95583.
- Bank fees: about 350-500 EUR at the start (DSK, Eurobank, UBB tariffs).
- Waste fee in Sofia 2026: press reports say the old method stays; no ordinance found.

## Unverified (example values in the app)
- 20 percent VAT on the notary fee: sources contradict each other.
- Property tax rate in Sofia (1.75 or 1.875 per mille, blogs only).
- Home insurance price, building maintenance fee, utilities (estimates).

## Coming in 2027
- VAT law changes for real estate (State Gazette no. 110 of 8 Dec 2026, from secondary sources) and +30 percent tax assessments (reported, final text not seen).

## Page 2: wages and home prices (wages_prices.csv)

All values are from Eurostat, Bulgaria, annual data.
Each row of the file has its own source and update date.

- HICP inflation, all items (prc_hicp_aind, CP00), 2015-2025, updated 2026-02-06.
- HICP inflation, housing and utilities (same dataset, CP04), 2015-2025.
- House price index (prc_hpi_a, 2015 = 100), 2015-2025, updated 2026-10-01.
- Net annual earnings, single person, 100 percent of average wage (earn_nt_net, EUR), 2015-2025, updated 2026-11-10.

Status: values were read through Eurostat's API from a summarised copy,
not from the raw files. Re-check them in the Eurostat Data Browser
before showing the project to others.


The wage index on the chart is calculated in the app:
net earnings divided by net earnings in 2015, times 100.

Net annual earnings: Eurostat marks the 2024 value with flag b (break in time series),
so 2015-2023 and 2024-2025 are not directly comparable. The chart compares earnings and
home prices only up to 2023. An earlier read of the 2024 value (1063.31) was a mistake in
a summarised copy; the full series shows 12759.75 for 2024 and 14449.94 for 2025.
The 2024 to 2025 growth (about 13 percent, my calculation) is consistent with NSI wages.
