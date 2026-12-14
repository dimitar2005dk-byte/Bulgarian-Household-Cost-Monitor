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
- 20 percent VAT on the notary fee: partly confirmed. Sofia City Court ruling No. 1430 of 14 June 2022 (ecase.justice.bg) says VAT-registered notaries charge VAT on top of the tariff fee. Not confirmed that every notary is VAT-registered.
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

## Page 3: family basket (data/basket_data.csv, data/basket_weights.csv)

- HICP annual average index, Bulgaria, 2015 = 100 (prc_hicp_aind, updated 2026-02-06): the 12 main groups CP01-CP12, all items CP00, and the sub-series CP041 (actual rentals), CP0451 (electricity), CP0722 (fuels), CP096 (package holidays), CP111 (catering services). 198 rows. Downloaded by data/fetch_basket.py directly from the Eurostat API, not from a summarised copy.
- HICP item weights, per mille (prc_hicp_inw), 2015-2025, downloaded by data/fetch_weights.py (132 rows; the weights add up to about 1000 each year). Downloaded but not used by the page yet.
- Eurostat marks both datasets as discontinued (replaced by prc_hicp_ainr and prc_hicp_iw, ECOICOP version 2). Data for 2026 onward will need the new datasets.

Status:
- Checked in the Eurostat Data Browser: the all-items series for Bulgaria, 2020-2025, and the dataset update date.
- Checked against the Eurostat API in a browser (2026-12-14): all 18 series, all years 2015-2025. The 2015 and 2025 values were compared one by one, and for every series the sum over all 11 years equals the sum in data/basket_data.csv (control sums, 198 values). All matched.
- Not checked: the Data Browser table view. The API is the same source, so this would only check the display.
- Health (CP06) falls in 2025: 124.89 to 118.60 in prc_hicp_aind, and 104.45 to 100.00 (2025 = 100) in prc_hicp_ainr. The reason is not known.

Approximations in the page (also written in the app):
- Electricity, heating and water uses CP04, which also includes rent.
- Other uses CP12 (miscellaneous goods and services).
- The family's spending shares are fixed for all years.

## Page 3: average values button (data/nsi_by_size_2024.csv)

- Source: NSI, "Household budgets" publication (Btdom2024), Table 7 "Total household expenditure by group and number of household members", 2024, average per household per year, in leva. https://old.nsi.bg/sites/default/files/files/publications/Btdom2024.pdf
- The year is 2024, not 2025. A breakdown by household size for 2025 was not found.
- Conversion to euro is done by the page with a formula: leva / 1.95583 (fixed rate) / 12 months. There is no scaling by the number of people: the page takes the column for the chosen size, 1 to 5 members.
- Checked (2026-12-14): the table was read twice from the text of the original PDF through a reading tool, with identical numbers in all rows, equal to data/nsi_by_size_2024.csv. It was not viewed on the PDF page itself, because the browser could not open the file. Internal checks: in each column the ten consumer groups add up to NSI's consumer total within 1 leva (rounding), and NSI's own per-person block equals the per-household total divided by the number of members.
- Unverified mappings: "Electricity, heating and water" (NSI group may include rent), "Leisure and culture" (NSI includes education), "Other" (NSI miscellaneous goods and services).
- Taxes and social contributions is the sum of two NSI groups (taxes plus social insurance contributions).
- Rent, restaurants, holidays and education are 0, because NSI does not report them separately.
- Limits: households of 3 or more members include children, and their number is not known here. Samples for 5 members are small, so values are not smooth between sizes. Savings and debt are not part of NSI's total expenditure.
- Earlier version: data/nsi_average_2025.csv (average per person, 2025) stays in the repository for reference and is not used by the page. Confirmed there: the total of 12,661 leva per person equals 6,473 euro in NSI's own euro row.

## Page 3: average values button, by children (data/nsi_by_children_2024.csv)

- Source: NSI, "Household budgets" 2024 (Btdom2024.pdf), Table 7, Section V (by number of children under 18), p. 88. https://old.nsi.bg/sites/default/files/files/publications/Btdom2024.pdf
- Year: 2024 (not 2025). Unit: BGN per household per year. The page converts to euro by formula: BGN / 1.95583 / 12.
- Columns: no children, 1 child, 2 children, 3 or more children. Taxes and social contributions are the sum of two NSI groups.
- Checked (2026-12-14): the table was read twice from the text of the original PDF and the numbers were identical to each other and to the file. It was not viewed on the PDF page itself. Internal checks: the sum of the 10 consumer groups equals the consumer total within 1 BGN; consumer total plus taxes, social contributions, transfers and other equals the total within 2 BGN.
- Unverified matches to the page's fields: electricity, heating and water (may include rent), leisure and culture (includes education), other.
- Rent, restaurants and cafes, holidays and education are set to 0 (NSI does not report them separately).
- Limits: the table does not say how many adults live in the household, so it cannot be combined with the table by household size. Values are group averages, not a rule for every family.
- Unexplained (unverified): electricity, heating and water is lower for 3 or more children (2756 BGN) than for 2 children (3149 BGN). The reason is not known. NSI does not explain it in the table.
