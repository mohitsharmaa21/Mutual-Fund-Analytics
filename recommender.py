
import sqlite3
from pathlib import Path

import pandas as pd


DB_PATH = Path(__file__).resolve().parent / "bluestock_mf.db"


def normalize_risk_grade(value):

    value = str(value).strip().lower()

    if value in ["low", "low risk", "conservative"]:
        return "Low"

    if value in [
        "moderate", "moderate risk",
        "medium", "medium risk", "moderately high"
    ]:
        return "Moderate"

    if value in [
        "high", "high risk", "very high", "aggressive"
    ]:
        return "High"

    return "Unmapped"


def recommend_funds(risk_appetite, top_n=3):

    risk_appetite = str(risk_appetite).strip().capitalize()

    if risk_appetite not in ["Low", "Moderate", "High"]:
        raise ValueError(
            "Choose Low, Moderate, or High risk appetite."
        )

    if not DB_PATH.exists():
        raise FileNotFoundError(
            f"Database not found: {DB_PATH}"
        )

    conn = sqlite3.connect(DB_PATH)

    try:

        query = """
            SELECT
                f.amfi_code,
                f.scheme_name,
                f.fund_house,
                p.risk_grade,
                p.sharpe_ratio
            FROM fact_performance p
            JOIN dim_fund f
                ON p.fund_key = f.fund_key
        """

        data = pd.read_sql_query(query, conn)

    finally:
        conn.close()

    data["sharpe_ratio"] = pd.to_numeric(
        data["sharpe_ratio"],
        errors="coerce"
    )

    data["normalized_risk_grade"] = (
        data["risk_grade"].apply(normalize_risk_grade)
    )

    result = data[
        data["normalized_risk_grade"] == risk_appetite
    ].dropna(
        subset=["sharpe_ratio"]
    )

    result = result.sort_values(
        "sharpe_ratio",
        ascending=False
    ).drop_duplicates(
        "amfi_code"
    ).head(top_n)

    return result[
        [
            "scheme_name",
            "fund_house",
            "risk_grade",
            "sharpe_ratio"
        ]
    ].reset_index(drop=True)


if __name__ == "__main__":

    print("\\nMUTUAL FUND RECOMMENDER")
    print("-----------------------")

    appetite = input(
        "Enter risk appetite (Low / Moderate / High): "
    )

    try:

        recommendations = recommend_funds(appetite)

        if recommendations.empty:
            print("No matching funds found.")

        else:
            print("\\nTop 3 recommended funds:")
            print(recommendations.to_string(index=False))

    except Exception as error:
        print("Error:", error)
