# Fetch HICP data for the family basket from Eurostat
import requests
import pandas as pd

URL = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_hicp_aind"

CATEGORIES = {
    "CP00": "All items",
    "CP01": "Food and non-alcoholic beverages",
    "CP02": "Alcohol and tobacco",
    "CP03": "Clothing and footwear",
    "CP04": "Housing, water, electricity, gas and other fuels",
    "CP05": "Furnishings and household equipment",
    "CP06": "Health",
    "CP07": "Transport",
    "CP08": "Communications",
    "CP09": "Recreation and culture",
    "CP10": "Education",
    "CP11": "Restaurants and hotels",
    "CP12": "Miscellaneous goods and services",
    "CP041": "Actual rentals for housing",
    "CP0451": "Electricity",
    "CP0722": "Fuels for personal transport",
    "CP096": "Package holidays",
    "CP111": "Catering services",
}


def get_category(code):
    params = {"geo": "BG", "unit": "INX_A_AVG", "coicop": code, "sinceTimePeriod": 2015}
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
                "indicator": "HICP_" + code,
                "value": value,
                "unit": "index 2015=100",
                "source": "Eurostat prc_hicp_aind",
                "updated": data["updated"][:10],
                "note": CATEGORIES.get(code, ""),
            })
    return rows


if __name__ == "__main__":
    all_rows = []
    for code in CATEGORIES:
        rows = get_category(code)
        print(code, len(rows), "rows")
        all_rows.extend(rows)
    table = pd.DataFrame(all_rows)
    table.to_csv("data/basket_data.csv", index=False)
    print("Saved", len(table), "rows to data/basket_data.csv")
