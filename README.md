# Future of Esports: Growth, Regional Shifts, and 2030 Outlook

**Portfolio Project — Data Science / Analytics**  
Demonstrates end-to-end data cleaning, exploratory analysis, visualization, and basic forecasting on esports industry trends.

## Overview
This project analyzes synthetic but realistic esports data (2015–2026) modeled on public 2025–2026 industry figures (audience ~640M, strong Asia-Pacific share, mobile title growth, rising co-streaming). It answers:

- How has the global esports audience and prize pool grown?
- Which regions dominate viewership?
- How fast are mobile titles gaining share?
- What does a simple linear forecast suggest for 2030?

## Data
- Generated dataset: `data/esports_trends.csv` (based on public trends from Newzoo, Statista, Esports Charts, and Esports Earnings reports).
- For a production version, replace with real data from:
  - [Kaggle Esports Earnings](https://www.kaggle.com/datasets/rankirsh/esports-earnings)
  - Riot Games / GRID Open Access API (LoL & VALORANT)
  - Esports Charts public summaries

## Key Findings (from this run)
- Steady audience and prize-pool growth across the decade.
- Asia-Pacific consistently accounts for the largest share of audience.
- Mobile titles show faster relative growth in later years.
- Simple linear model projects continued audience expansion through 2030 (see `outputs/audience_forecast.png`).

## Project Structure
```
future-of-esports/
├── README.md
├── requirements.txt
├── data/
│   └── esports_trends.csv
├── src/
│   ├── generate_data.py
│   └── analysis.py
├── outputs/          # charts and summary CSVs
└── notebooks/        # optional Jupyter exploration
```

## How to Run
```bash
pip install -r requirements.txt
python src/generate_data.py   # creates the CSV
python src/analysis.py        # runs full analysis + saves charts
```

## Skills Demonstrated
- Data generation & cleaning (pandas)
- Exploratory analysis and aggregation
- Professional visualizations (matplotlib / seaborn)
- Basic predictive modeling (scikit-learn LinearRegression)
- Clear documentation and reproducible structure

## Limitations
- Dataset is synthetic for demonstration; real Kaggle or API data would improve accuracy.
- Forecast is a simple linear model — more advanced time-series methods (Prophet, ARIMA) would be stronger for production.
- Does not include live betting volume or detailed sponsorship breakdowns.

## Next Steps / Extensions
- Pull real Esports Earnings or GRID API data.
- Add interactive Plotly dashboards.
- Incorporate co-streaming share trends more deeply.
- Build a small Streamlit app for the visuals.

---
*Built as a portfolio piece for Data Science AAS pathway. All analysis code is original and fully reproducible.*
