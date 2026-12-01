"""Fetch a World Development Indicators panel from the official World Bank API.

Output: data/wdi_2000_2023.csv  (one row per country-year, real economies only)
Source: World Bank, World Development Indicators (CC BY 4.0), https://data.worldbank.org
Only `requests` and `pandas` are needed (both are preinstalled in Google Colab).
"""
import time
from pathlib import Path

import pandas as pd
import requests

API = "https://api.worldbank.org/v2"
START_YEAR, END_YEAR = 2000, 2023

# World Bank series code -> readable column name
INDICATORS = {
    "NY.GDP.MKTP.CD": "gdp_current_usd",
    "NY.GDP.PCAP.CD": "gdp_per_capita_usd",
    "NY.GDP.MKTP.KD.ZG": "gdp_growth_pct",
    "SP.POP.TOTL": "population",
    "SP.POP.GROW": "population_growth_pct",
    "FP.CPI.TOTL.ZG": "inflation_cpi_pct",
    "SL.UEM.TOTL.ZS": "unemployment_pct",
    "SP.DYN.LE00.IN": "life_expectancy_years",
    "SE.XPD.TOTL.GD.ZS": "education_expenditure_pct_gdp",
    "SH.XPD.CHEX.GD.ZS": "health_expenditure_pct_gdp",
    "NE.TRD.GNFS.ZS": "trade_pct_gdp",
    "BX.KLT.DINV.WD.GD.ZS": "fdi_net_inflows_pct_gdp",
    "EG.ELC.ACCS.ZS": "electricity_access_pct",
    "IT.NET.USER.ZS": "internet_users_pct",
    "AG.LND.ARBL.ZS": "arable_land_pct",
    "SP.URB.TOTL.IN.ZS": "urban_population_pct",
    "SP.DYN.TFRT.IN": "fertility_rate",
    "SH.DYN.MORT": "under5_mortality_per_1000",
}


def get_json(url, params, retries=6):
    """GET a World Bank API page, waiting longer after each failure (e.g. 429 Too Many Requests)."""
    for attempt in range(retries):
        try:
            resp = requests.get(url, params={**params, "format": "json"}, timeout=60)
            if resp.status_code == 200:
                return resp.json()
            reason = f"HTTP {resp.status_code}"
        except requests.RequestException as err:
            reason = str(err)
        wait = 5 * 2 ** attempt
        print(f"  {reason} - retrying in {wait}s")
        time.sleep(wait)
    raise RuntimeError(f"Could not download {url}")


def fetch_metadata():
    """Name, region and income group of every real economy (regional aggregates excluded)."""
    _, rows = get_json(f"{API}/country", {"per_page": 500})
    meta = pd.DataFrame([{
        "iso3": r["id"],
        "country": r["name"],
        "region": r["region"]["value"].strip(),
        "income_group": r["incomeLevel"]["value"].strip(),
        "latitude": pd.to_numeric(r["latitude"], errors="coerce"),
        "longitude": pd.to_numeric(r["longitude"], errors="coerce"),
    } for r in rows if r["region"]["value"] != "Aggregates"])
    return meta


def fetch_series(code):
    """One indicator for all countries and years, in a single request."""
    _, rows = get_json(
        f"{API}/country/all/indicator/{code}",
        {"date": f"{START_YEAR}:{END_YEAR}", "per_page": 20000},
    )
    return pd.DataFrame({
        "iso3": [r["countryiso3code"] for r in rows],
        "year": [int(r["date"]) for r in rows],
        INDICATORS[code]: [r["value"] for r in rows],
    })


def build_dataset():
    meta = fetch_metadata()
    df = meta.merge(pd.DataFrame({"year": range(START_YEAR, END_YEAR + 1)}), how="cross")
    for i, code in enumerate(INDICATORS, 1):
        print(f"[{i}/{len(INDICATORS)}] {code} -> {INDICATORS[code]}")
        df = df.merge(fetch_series(code), on=["iso3", "year"], how="left")
        time.sleep(1)  # be polite to the API
    return df.sort_values(["country", "year"]).reset_index(drop=True)


if __name__ == "__main__":
    out = Path("data/wdi_2000_2023.csv")
    out.parent.mkdir(exist_ok=True)
    data = build_dataset()
    data.to_csv(out, index=False)
    print(f"Saved {out}  shape={data.shape}")
