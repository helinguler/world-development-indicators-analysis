# Exploratory Data Visualization of World Development Indicators

Data Visualization course, Assignment 2: exploratory and interactive visualization of a world economy dataset, combined with machine learning (classification and clustering).

## Files

| File | Description |
|---|---|
| `wdi_analysis.ipynb` | Main notebook: data loading, preprocessing, visualizations, machine learning |
| `fetch_wdi.py` | Downloads the dataset from the World Bank API |
| `data/wdi_2000_2023.csv` | Dataset snapshot (downloaded 25 Nov 2026) |

## Dataset

- **Source:** World Bank, [World Development Indicators](https://data.worldbank.org) (licence: CC BY 4.0)
- **Coverage:** 217 economies × 24 years (2000–2023) = 5,208 rows, 25 columns
- **Columns:** country, ISO3 code, region, income group, latitude/longitude, year and 18 indicators (GDP, growth, inflation, unemployment, life expectancy, education and health spending, trade, FDI, electricity access, internet use, arable land, urbanisation, fertility, under-5 mortality)

To download a fresh copy:

```bash
python fetch_wdi.py
```
