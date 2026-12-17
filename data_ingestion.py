
import pandas as pd
import os

RAW_PATH = "."
REPORT_PATH = "reports"

os.makedirs(REPORT_PATH, exist_ok=True)

datasets = {
    "fund_master": "01_fund_master.csv",
    "nav_history": "02_nav_history.csv",
    "aum_by_fund_house": "03_aum_by_fund_house.csv",
    "monthly_sip_inflows": "04_monthly_sip_inflows.csv",
    "category_inflows": "05_category_inflows.csv",
    "industry_folio_count": "06_industry_folio_count.csv",
    "scheme_performance": "07_scheme_performance.csv",
    "investor_transactions": "08_investor_transactions.csv",
    "portfolio_holdings": "09_portfolio_holdings.csv",
    "benchmark_indices": "10_benchmark_indices.csv"
}

quality_reports = []

for name, filename in datasets.items():

    filepath = os.path.join(RAW_PATH, filename)

    if not os.path.exists(filepath):
        print(f"Missing file: {filename}")
        continue

    df = pd.read_csv(filepath)

    print("\n" + "=" * 60)
    print("DATASET:", name.upper())
    print("=" * 60)

    print("Shape:", df.shape)
    print("\nData Types:\n", df.dtypes)
    print("\nFirst Five Rows:\n", df.head())
    print("\nMissing Values:\n", df.isnull().sum())
    print("\nDuplicate Rows:", df.duplicated().sum())

    quality_reports.append({
        "dataset": name,
        "rows": df.shape[0],
        "columns": df.shape[1],
        "missing_values": df.isnull().sum().sum(),
        "duplicate_rows": df.duplicated().sum()
    })

quality_df = pd.DataFrame(quality_reports)

quality_df.to_csv(
    os.path.join(REPORT_PATH, "initial_data_quality.csv"),
    index=False
)

print("\nDATA INGESTION COMPLETED!")
print(quality_df)
