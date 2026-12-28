"""
Bluestock Mutual Fund Analytics
Reproducible ETL Pipeline

Usage:
    python scripts/etl_pipeline.py
"""

from pathlib import Path
import pandas as pd
import numpy as np



DATASETS = {'fund_master': '01_fund_master.csv', 'nav_history': '02_nav_history.csv', 'aum_by_fund_house': '03_aum_by_fund_house.csv', 'monthly_sip_inflows': '04_monthly_sip_inflows.csv', 'category_inflows': '05_category_inflows.csv', 'industry_folio_count': '06_industry_folio_count.csv', 'scheme_performance': '07_scheme_performance.csv', 'investor_transactions': '08_investor_transactions.csv', 'portfolio_holdings': '09_portfolio_holdings.csv', 'benchmark_indices': '10_benchmark_indices.csv'}


def convert_numeric(df, columns):
    for col in columns:
        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )
    return df


def remove_duplicates(df):
    return df.drop_duplicates().reset_index(drop=True)


def quality_report(data):
    records = []

    for name, df in data.items():
        records.append({
            "Dataset": name,
            "Rows": len(df),
            "Columns": len(df.columns),
            "Missing Values": int(df.isna().sum().sum()),
            "Duplicate Rows": int(df.duplicated().sum())
        })

    return pd.DataFrame(records)


def clean_fund_master(df):

    df = df.copy()

    df = convert_numeric(df, [
        "amfi_code",
        "expense_ratio_pct",
        "exit_load_pct",
        "min_sip_amount",
        "min_lumpsum_amount"
    ])

    df["launch_date"] = pd.to_datetime(
        df["launch_date"],
        errors="coerce"
    )

    df = df.dropna(subset=["amfi_code"])

    df["amfi_code"] = df["amfi_code"].astype(int)

    df = df.drop_duplicates(
        subset=["amfi_code"],
        keep="first"
    )

    return df.reset_index(drop=True)


def clean_nav_history(df):

    df = df.copy()

    df = convert_numeric(df, [
        "amfi_code",
        "nav"
    ])

    df["date"] = pd.to_datetime(
        df["date"],
        errors="coerce"
    )

    df = df.dropna(
        subset=["amfi_code", "date"]
    )

    df["amfi_code"] = df["amfi_code"].astype(int)

    df = df.sort_values(
        ["amfi_code", "date"]
    )

    df = df.drop_duplicates(
        subset=["amfi_code", "date"],
        keep="last"
    )

    nav_groups = []

    for code, group in df.groupby("amfi_code"):

        group = group.sort_values("date")
        group = group.set_index("date")

        original_dates = group.index

        daily_dates = pd.date_range(
            start=group.index.min(),
            end=group.index.max(),
            freq="D"
        )

        group = group.reindex(daily_dates)

        group["amfi_code"] = code

        group["nav"] = group["nav"].ffill()

        group["is_imputed_nav"] = (
            ~group.index.isin(original_dates)
        )

        group.index.name = "date"

        nav_groups.append(
            group.reset_index()
        )

    if not nav_groups:
        raise ValueError("No valid NAV records found.")

    df = pd.concat(
        nav_groups,
        ignore_index=True
    )

    invalid_nav = (
        df["nav"].isna()
        | (df["nav"] <= 0)
    )

    print(
        "Invalid NAV records removed:",
        invalid_nav.sum()
    )

    df = df.loc[~invalid_nav]

    df = df.sort_values(
        ["amfi_code", "date"]
    )

    return df.reset_index(drop=True)


def clean_aum(df):

    df = df.copy()

    df["date"] = pd.to_datetime(
        df["date"],
        errors="coerce"
    )

    df = convert_numeric(df, [
        "aum_lakh_crore",
        "aum_crore",
        "num_schemes"
    ])

    return remove_duplicates(df)


def clean_sip(df):

    df = df.copy()

    df["month"] = pd.to_datetime(
        df["month"],
        format="%Y-%m",
        errors="coerce"
    )

    df = convert_numeric(df, [
        "sip_inflow_crore",
        "active_sip_accounts_crore",
        "new_sip_accounts_lakh",
        "sip_aum_lakh_crore",
        "yoy_growth_pct"
    ])

    df["yoy_growth_missing"] = (
        df["yoy_growth_pct"].isna()
    )

    return remove_duplicates(df)


def clean_category_inflows(df):

    df = df.copy()

    df["month"] = pd.to_datetime(
        df["month"],
        format="%Y-%m",
        errors="coerce"
    )

    df = convert_numeric(df, [
        "net_inflow_crore"
    ])

    df["category"] = (
        df["category"]
        .astype("string")
        .str.strip()
    )

    return remove_duplicates(df)


def clean_folio(df):

    df = df.copy()

    df["month"] = pd.to_datetime(
        df["month"],
        format="%Y-%m",
        errors="coerce"
    )

    df = convert_numeric(df, [
        "total_folios_crore",
        "equity_folios_crore",
        "debt_folios_crore",
        "hybrid_folios_crore",
        "others_folios_crore"
    ])

    return remove_duplicates(df)


def clean_performance(df):

    df = df.copy()

    numeric_columns = [
        "return_1yr_pct",
        "return_3yr_pct",
        "return_5yr_pct",
        "benchmark_3yr_pct",
        "alpha",
        "beta",
        "sharpe_ratio",
        "sortino_ratio",
        "std_dev_ann_pct",
        "max_drawdown_pct",
        "aum_crore",
        "expense_ratio_pct",
        "morningstar_rating"
    ]

    df = convert_numeric(
        df,
        numeric_columns
    )

    df["expense_ratio_valid"] = (
        df["expense_ratio_pct"].between(
            0.1,
            2.5
        )
    )

    return_columns = [
        "return_1yr_pct",
        "return_3yr_pct",
        "return_5yr_pct"
    ]

    df["return_anomaly"] = (
        df[return_columns].lt(-100).any(axis=1)
        |
        df[return_columns].gt(200).any(axis=1)
    )

    df["risk_metric_anomaly"] = (
        (df["beta"] < 0)
        |
        (df["std_dev_ann_pct"] < 0)
        |
        (df["max_drawdown_pct"] > 0)
        |
        (df["max_drawdown_pct"] < -100)
    )

    return remove_duplicates(df)


def clean_transactions(df):

    df = df.copy()

    df["transaction_type"] = (
        df["transaction_type"]
        .astype("string")
        .str.strip()
        .str.lower()
        .map({
            "sip": "SIP",
            "lumpsum": "Lumpsum",
            "lump sum": "Lumpsum",
            "redemption": "Redemption"
        })
        .fillna(
            df["transaction_type"]
            .astype("string")
            .str.strip()
        )
    )

    df["transaction_date"] = pd.to_datetime(
        df["transaction_date"],
        errors="coerce"
    )

    df = convert_numeric(df, [
        "amount_inr"
    ])

    df["kyc_status"] = (
        df["kyc_status"]
        .astype("string")
        .str.strip()
        .str.title()
    )

    df["kyc_status_valid"] = (
        df["kyc_status"].isin([
            "Verified",
            "Pending"
        ])
    )

    df["transaction_type_valid"] = (
        df["transaction_type"].isin([
            "SIP",
            "Lumpsum",
            "Redemption"
        ])
    )

    df = df.dropna(
        subset=[
            "transaction_date",
            "amount_inr"
        ]
    )

    df = df[
        df["amount_inr"] > 0
    ]

    return remove_duplicates(df)


def clean_portfolio(df):

    df = df.copy()

    df = convert_numeric(df, [
        "amfi_code",
        "weight_pct",
        "market_value_cr",
        "current_price_inr"
    ])

    df["portfolio_date"] = pd.to_datetime(
        df["portfolio_date"],
        errors="coerce"
    )

    df = df.dropna(
        subset=[
            "amfi_code",
            "portfolio_date"
        ]
    )

    df["amfi_code"] = df["amfi_code"].astype(int)

    return remove_duplicates(df)


def clean_benchmark(df):

    df = df.copy()

    df["date"] = pd.to_datetime(
        df["date"],
        errors="coerce"
    )

    df = convert_numeric(df, [
        "close_value"
    ])

    df = df.dropna(
        subset=[
            "date",
            "close_value"
        ]
    )

    df = df[
        df["close_value"] > 0
    ]

    df = df.drop_duplicates(
        subset=[
            "date",
            "index_name"
        ],
        keep="last"
    )

    return df.reset_index(drop=True)


CLEANING_FUNCTIONS = {
    'fund_master': clean_fund_master,
    'nav_history': clean_nav_history,
    'aum_by_fund_house': clean_aum,
    'monthly_sip_inflows': clean_sip,
    'category_inflows': clean_category_inflows,
    'industry_folio_count': clean_folio,
    'scheme_performance': clean_performance,
    'investor_transactions': clean_transactions,
    'portfolio_holdings': clean_portfolio,
    'benchmark_indices': clean_benchmark,
}


def extract_data(raw_path):

    raw_path = Path(raw_path)

    missing_files = [
        filename
        for filename in DATASETS.values()
        if not (raw_path / filename).is_file()
    ]

    if missing_files:
        raise FileNotFoundError(
            "Missing raw CSV files:\n"
            + "\n".join(missing_files)
        )

    raw_data = {}

    for name, filename in DATASETS.items():

        filepath = raw_path / filename

        df = pd.read_csv(filepath)

        raw_data[name] = df

        print(
            f"{name}: {df.shape}"
        )

    print("\nAll 10 datasets loaded successfully!")

    return raw_data


def transform_data(raw_data):

    cleaned_data = {}

    for name, cleaning_function in CLEANING_FUNCTIONS.items():

        print(f"\nCleaning: {name}")

        cleaned_df = cleaning_function(
            raw_data[name]
        )

        cleaned_data[name] = cleaned_df

        print(
            f"Before: {raw_data[name].shape}"
        )

        print(
            f"After : {cleaned_df.shape}"
        )

    print("\nAll 10 datasets cleaned successfully!")

    return cleaned_data


def load_data(cleaned_data, processed_path):

    processed_path = Path(processed_path)

    processed_path.mkdir(
        parents=True,
        exist_ok=True
    )

    for name, df in cleaned_data.items():

        filename = DATASETS[name]

        output_path = (
            processed_path / filename
        )

        df.to_csv(
            output_path,
            index=False
        )

        print(
            f"Saved: {filename} | "
            f"Shape: {df.shape}"
        )

    print("\nAll 10 processed CSV files saved!")


def validate_data(cleaned_data):

    nav = cleaned_data["nav_history"]

    transactions = cleaned_data[
        "investor_transactions"
    ]

    benchmark = cleaned_data[
        "benchmark_indices"
    ]

    fund_master = cleaned_data[
        "fund_master"
    ]

    checks = {
        "NAV has no missing values":
            not nav["nav"].isna().any(),

        "NAV is positive":
            (nav["nav"] > 0).all(),

        "No duplicate scheme-date NAV":
            not nav.duplicated(
                ["amfi_code", "date"]
            ).any(),

        "Transaction amounts are positive":
            (transactions["amount_inr"] > 0).all(),

        "Transaction dates are available":
            not transactions[
                "transaction_date"
            ].isna().any(),

        "Fund master codes are unique":
            fund_master[
                "amfi_code"
            ].is_unique,

        "Benchmark values are positive":
            (benchmark["close_value"] > 0).all(),

        "All 10 datasets available":
            len(cleaned_data) == 10,

        "All datasets are non-empty":
            all(
                not df.empty
                for df in cleaned_data.values()
            )
    }

    validation_df = pd.DataFrame(
        [
            {
                "Validation": name,
                "Status": "PASS" if passed else "FAIL"
            }
            for name, passed in checks.items()
        ]
    )

    print("\nDATA VALIDATION")
    print("=" * 60)

    print(
        validation_df.to_string(index=False)
    )

    failed = [
        name
        for name, passed in checks.items()
        if not passed
    ]

    if failed:
        raise ValueError(
            "Validation failed:\n"
            + "\n".join(failed)
        )

    return validation_df


def generate_reports(
    raw_data,
    cleaned_data,
    validation_df,
    report_path
):

    report_path = Path(report_path)

    report_path.mkdir(
        parents=True,
        exist_ok=True
    )

    initial_quality = quality_report(
        raw_data
    )

    final_quality = quality_report(
        cleaned_data
    )

    summary = []

    for name in raw_data:

        summary.append({
            "Dataset": name,
            "Original Rows": len(raw_data[name]),
            "Cleaned Rows": len(cleaned_data[name]),
            "Original Columns": len(
                raw_data[name].columns
            ),
            "Cleaned Columns": len(
                cleaned_data[name].columns
            ),
            "Original Missing Values": int(
                raw_data[name].isna().sum().sum()
            ),
            "Cleaned Missing Values": int(
                cleaned_data[name].isna().sum().sum()
            ),
            "Original Duplicate Rows": int(
                raw_data[name].duplicated().sum()
            ),
            "Cleaned Duplicate Rows": int(
                cleaned_data[name].duplicated().sum()
            )
        })

    summary_df = pd.DataFrame(summary)

    initial_quality.to_csv(
        report_path / "etl_initial_quality.csv",
        index=False
    )

    final_quality.to_csv(
        report_path / "etl_final_quality.csv",
        index=False
    )

    summary_df.to_csv(
        report_path / "etl_cleaning_summary.csv",
        index=False
    )

    validation_df.to_csv(
        report_path / "etl_validation_report.csv",
        index=False
    )

    print("\nQuality reports saved successfully!")

    return summary_df


def run_etl(
    raw_path,
    processed_path,
    report_path
):

    print("=" * 70)
    print("BLUESTOCK MUTUAL FUND ANALYTICS")
    print("ETL PIPELINE STARTED")
    print("=" * 70)

    print("\n[1/5] EXTRACT")

    raw_data = extract_data(
        raw_path
    )

    print("\n[2/5] TRANSFORM")

    cleaned_data = transform_data(
        raw_data
    )

    print("\n[3/5] VALIDATE")

    validation_df = validate_data(
        cleaned_data
    )

    print("\n[4/5] LOAD")

    load_data(
        cleaned_data,
        processed_path
    )

    print("\n[5/5] GENERATE REPORTS")

    summary_df = generate_reports(
        raw_data,
        cleaned_data,
        validation_df,
        report_path
    )

    print("\n" + "=" * 70)
    print("ETL PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 70)

    return {
        "raw_data": raw_data,
        "cleaned_data": cleaned_data,
        "validation": validation_df,
        "summary": summary_df
    }




if __name__ == "__main__":

    PROJECT_ROOT = Path(__file__).resolve().parent.parent

    RAW_PATH = PROJECT_ROOT / "data" / "raw"

    PROCESSED_PATH = PROJECT_ROOT / "data" / "processed"

    REPORT_PATH = PROJECT_ROOT / "reports"

    run_etl(
        raw_path=RAW_PATH,
        processed_path=PROCESSED_PATH,
        report_path=REPORT_PATH
    )
