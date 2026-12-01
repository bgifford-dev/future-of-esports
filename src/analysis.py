"""
Future of Esports — Full Analysis Pipeline
Clean, modular, portfolio-grade code.
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

DATA_PATH = Path(__file__).parent.parent / "data" / "esports_trends.csv"
OUTPUT_DIR = Path(__file__).parent.parent / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid", palette="husl")
plt.rcParams["figure.figsize"] = (12, 6)
plt.rcParams["figure.dpi"] = 120

def load_and_clean(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["year"] = df["year"].astype(int)
    df = df.dropna()
    df = df[df["audience_millions"] > 0]
    return df

def yearly_summary(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("year")
        .agg(
            total_audience=("audience_millions", "sum"),
            total_prize=("prize_pool_millions_usd", "sum"),
            avg_peak=("peak_viewers", "mean"),
            avg_co_stream=("co_stream_share", "mean"),
        )
        .reset_index()
    )

def plot_growth(summary: pd.DataFrame):
    fig, ax1 = plt.subplots()
    ax1.plot(summary["year"], summary["total_audience"], marker="o", label="Audience (M)", color="#1f77b4")
    ax1.set_xlabel("Year")
    ax1.set_ylabel("Total Audience (millions)", color="#1f77b4")
    ax2 = ax1.twinx()
    ax2.plot(summary["year"], summary["total_prize"], marker="s", label="Prize Pools ($M)", color="#ff7f0e")
    ax2.set_ylabel("Total Prize Pools (millions USD)", color="#ff7f0e")
    plt.title("Esports Audience & Prize Pool Growth (2015–2026)")
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "growth_trends.png", bbox_inches="tight")
    plt.close()

def plot_regional(df: pd.DataFrame):
    regional = df.groupby("region")["audience_millions"].sum().sort_values(ascending=False)
    fig, ax = plt.subplots()
    regional.plot(kind="barh", ax=ax, color=sns.color_palette("viridis", len(regional)))
    ax.set_title("Total Audience Share by Region (2015–2026)")
    ax.set_xlabel("Audience (millions)")
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "regional_audience.png", bbox_inches="tight")
    plt.close()

def plot_mobile_vs_pc(df: pd.DataFrame):
    mobile = df.groupby(["year", "mobile_title"])["audience_millions"].sum().unstack()
    fig, ax = plt.subplots()
    mobile.plot(ax=ax, marker="o")
    ax.set_title("Mobile vs Non-Mobile Title Audience Over Time")
    ax.set_ylabel("Audience (millions)")
    ax.legend(["PC / Console", "Mobile"])
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "mobile_growth.png", bbox_inches="tight")
    plt.close()

def simple_forecast(summary: pd.DataFrame):
    X = summary[["year"]].values
    y = summary["total_audience"].values
    model = LinearRegression().fit(X, y)
    future_years = np.array([[2027], [2028], [2029], [2030]])
    preds = model.predict(future_years)
    r2 = r2_score(y, model.predict(X))
    
    fig, ax = plt.subplots()
    ax.plot(summary["year"], y, marker="o", label="Historical")
    ax.plot(future_years.flatten(), preds, marker="x", linestyle="--", label="Forecast")
    ax.set_title(f"Audience Forecast to 2030 (R² = {r2:.3f})")
    ax.set_ylabel("Total Audience (millions)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "audience_forecast.png", bbox_inches="tight")
    plt.close()
    
    return dict(zip(future_years.flatten(), preds.round(1))), r2

def top_games(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("game")
        .agg(total_audience=("audience_millions", "sum"), total_prize=("prize_pool_millions_usd", "sum"))
        .sort_values("total_audience", ascending=False)
        .head(8)
    )

def main():
    df = load_and_clean(DATA_PATH)
    summary = yearly_summary(df)
    
    plot_growth(summary)
    plot_regional(df)
    plot_mobile_vs_pc(df)
    forecast, r2 = simple_forecast(summary)
    games = top_games(df)
    
    print("=== Yearly Summary ===")
    print(summary.round(1).to_string(index=False))
    print("\n=== Top Games by Audience ===")
    print(games.round(1))
    print("\n=== 2030 Audience Forecast ===")
    for yr, val in forecast.items():
        print(f"{yr}: {val} million")
    print(f"Model R²: {r2:.3f}")
    
    summary.to_csv(OUTPUT_DIR / "yearly_summary.csv", index=False)
    games.to_csv(OUTPUT_DIR / "top_games.csv")
    print(f"\nOutputs saved to {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
