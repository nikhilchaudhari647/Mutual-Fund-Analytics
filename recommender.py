
import pandas as pd
import numpy as np
from pathlib import Path

BASE = Path(__file__).resolve().parent

def recommend_funds(risk_appetite):

    risk_mapping = {
        "Low": ["Low"],
        "Moderate": ["Moderate"],
        "High": ["High", "Very High", "Moderately High"]
    }

    if risk_appetite not in risk_mapping:
        raise ValueError("Choose Low, Moderate, or High")

    nav = pd.read_csv(
        BASE / "data/processed/02_nav_history_cleaned.csv"
    )

    funds = pd.read_csv(
        BASE / "data/processed/01_fund_master_cleaned.csv"
    )

    nav["date"] = pd.to_datetime(nav["date"])
    nav = nav.sort_values(["amfi_code", "date"])

    nav["daily_return"] = (
        nav.groupby("amfi_code")["nav"].pct_change(fill_method=None)
    )

    stats = nav.groupby("amfi_code")["daily_return"].agg(
        avg_return="mean",
        std_return="std"
    ).reset_index()

    stats["sharpe_ratio"] = (
        stats["avg_return"] /
        stats["std_return"].replace(0, np.nan)
    ) * np.sqrt(252)

    result = funds.merge(stats, on="amfi_code", how="inner")

    result = result[
        result["risk_category"].isin(
            risk_mapping[risk_appetite]
        )
    ].dropna(subset=["sharpe_ratio"])

    result = result.sort_values(
        "sharpe_ratio", ascending=False
    ).head(3)

    return result[
        ["scheme_name", "risk_category", "sharpe_ratio"]
    ]


if __name__ == "__main__":

    appetite = input(
        "Enter Risk Appetite (Low/Moderate/High): "
    ).strip().title()

    try:
        recommendations = recommend_funds(appetite)

        print("\nTop 3 Recommended Mutual Funds:")
        print(recommendations.to_string(index=False))

        if recommendations.empty:
            print("No matching funds available.")

    except ValueError as error:
        print(error)
