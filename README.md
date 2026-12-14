# Data Visualization of World Development Indicators (2000–2023)

How has the world developed since 2000, and what separates rich countries from poor ones? This project explores these questions with interactive charts and two machine learning methods, using open data from the World Bank.

[**Open the notebook in Google Colab**](https://colab.research.google.com/github/helinguler/world-development-indicators-analysis/blob/main/wdi_analysis.ipynb). The charts are saved in the notebook, so you can use them right away. To run the code yourself, choose **Runtime → Run all**.

## Data

- **Source:** World Bank, [World Development Indicators](https://databank.worldbank.org/source/world-development-indicators) (CC BY 4.0), downloaded on 25 November 2026
- **Raw data:** 217 economies × 24 years, 18 indicators on economy, people, health and education, infrastructure and land
- **After cleaning:** 159 economies, 17 indicators, 3,816 rows

## Visualizations

| # | Chart | What it shows |
|---|---|---|
| 1 | Animated world map | Income per person in every country, year by year |
| 2 | Treemap | Size and growth of each economy |
| 3 | Small multiples | How the 2008–09 and 2020 crises hit each region |
| 4 | Animated bubble chart | Income and life expectancy |
| 5 | Correlation heatmap | Which indicators are linked across countries |
| 6 | Line chart with a peer band | Türkiye compared with similar countries |
| 7 | Confusion matrices and feature importance | How well income groups can be predicted |
| 8 | Parallel coordinates | Groups of countries with similar profiles |

All eight charts are interactive.

## Machine learning

- **Classification:** Logistic Regression and Random Forest predict a country's income group without using any income data. Both classify about 75 % of the test data correctly.
- **Clustering:** K-Means finds four groups of countries: three levels of development and a small group of economies in crisis.

## Files

| File | Description |
|---|---|
| `wdi_analysis.ipynb` | The full analysis |
| `data/wdi_2000_2023.csv` | The dataset used in the notebook |
| `fetch_wdi.py` | Downloads a fresh copy of the data from the World Bank API |

## Run it locally

```bash
pip install jupyter numpy pandas scipy scikit-learn matplotlib seaborn plotly
jupyter notebook wdi_analysis.ipynb
```
