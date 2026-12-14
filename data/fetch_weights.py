# Fetch official HICP item weights (per mille) for Bulgaria
import requests
import pandas as pd
from fetch_basket import CATEGORIES

URL = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_hicp_inw"

GROUPS = [c for c in CATEGORIES if len(c) == 4 and c != "CP00"]


def get_weights(code):
    params = {"geo": "BG", "coicop": code, "sinceTimePeriod": 2015}
    response = requests.get(URL, params=params, timeout=60)
    response.raise_for_status()
    data = response.json()
    years = data["dimension"]["time"]["category"]["index"]
    values = data["value"]
    if isinstance(values, list):
        values = {str(i): v for i, v in enumerate(values)}
    rows = []
    for year, position in years.items():
        value = values.get(str(position))
        if value is not None:
            rows.append({
                "year": int(year),
                "indicator": "WEIGHT_" + code,
                "value": value,
                "unit": "per mille",
                "source": "Eurostat prc_hicp_inw",
                "updated": data["updated"][:10],
                "note": CATEGORIES[code],
            })
    return rows


if __name__ == "__main__":
    all_rows = []
    for code in GROUPS:
        rows = get_weights(code)
        print(code, len(rows), "rows")
        all_rows.extend(rows)
    table = pd.DataFrame(all_rows)
    table.to_csv("data/basket_weights.csv", index=False)
    print("Saved", len(table), "rows to data/basket_weights.csv")
    print("Sum of weights per year (should be 1000):")
    print(table.groupby("year")["value"].sum().round(2))
