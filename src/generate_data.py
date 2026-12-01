"""
Generate realistic synthetic esports dataset based on 2025-2026 public trends.
For portfolio demonstration. Replace with real Kaggle/EsportsEarnings data for production.
"""
import pandas as pd
import numpy as np
from pathlib import Path

np.random.seed(42)

years = list(range(2015, 2027))
regions = ["Asia-Pacific", "North America", "Europe", "Latin America", "Middle East & Africa"]
games = [
    "League of Legends", "Counter-Strike 2", "Dota 2", "VALORANT",
    "Mobile Legends: Bang Bang", "Free Fire", "Fortnite", "PUBG Mobile"
]

rows = []
for year in years:
    base_audience = 300 + (year - 2015) * 35  # millions, growing
    base_revenue = 1.2 + (year - 2015) * 0.35  # billions
    for region in regions:
        region_mult = {
            "Asia-Pacific": 0.57,
            "North America": 0.12,
            "Europe": 0.18,
            "Latin America": 0.08,
            "Middle East & Africa": 0.05
        }[region]
        for game in games:
            game_mult = np.random.uniform(0.6, 1.4)
            audience = base_audience * region_mult * game_mult * np.random.uniform(0.8, 1.2)
            prize_pool = (base_revenue * 40) * region_mult * game_mult * np.random.uniform(0.5, 1.5)  # millions
            hours_watched = audience * np.random.uniform(8, 25)
            peak_viewers = audience * np.random.uniform(0.008, 0.025) * 1_000_000
            co_stream_share = min(0.55, 0.25 + (year - 2018) * 0.03) if year >= 2019 else 0.1
            
            rows.append({
                "year": year,
                "region": region,
                "game": game,
                "audience_millions": round(audience, 2),
                "prize_pool_millions_usd": round(prize_pool, 2),
                "hours_watched_millions": round(hours_watched, 1),
                "peak_viewers": int(peak_viewers),
                "co_stream_share": round(co_stream_share, 3),
                "mobile_title": game in ["Mobile Legends: Bang Bang", "Free Fire", "PUBG Mobile"]
            })

df = pd.DataFrame(rows)
out = Path("/workspace/artifacts/future-of-esports/data/esports_trends.csv")
df.to_csv(out, index=False)
print(f"Generated {len(df)} rows → {out}")
print(df.head())
print("\nSummary stats:")
print(df.groupby("year")[["audience_millions", "prize_pool_millions_usd"]].sum().round(1))
