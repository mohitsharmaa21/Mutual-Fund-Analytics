# Bluestock Mutual Fund Analytics – Data Dictionary

This document describes the database tables, columns, data types, and source datasets.

## Database: bluestock_mf.db


## Table: benchmark_indices

| Column Name | Data Type | Business Definition |
|---|---|---|
| date | TEXT | Date |
| index_name | TEXT | Index name |
| close_value | FLOAT | Close value |

**Primary Key:** []

**Foreign Keys:** `[]`

**Source:** Corresponding processed CSV or derived dimension/fact dataset.


## Table: category_inflows

| Column Name | Data Type | Business Definition |
|---|---|---|
| month | TEXT | Month |
| category | TEXT | Category |
| net_inflow_crore | FLOAT | Net inflow crore |

**Primary Key:** []

**Foreign Keys:** `[]`

**Source:** Corresponding processed CSV or derived dimension/fact dataset.


## Table: dim_date

| Column Name | Data Type | Business Definition |
|---|---|---|
| date_key | INTEGER | Date key |
| full_date | TEXT | Full date |
| year | INTEGER | Year |
| quarter | INTEGER | Quarter |
| month | INTEGER | Month |
| month_name | TEXT | Month name |
| day | INTEGER | Day |
| day_name | TEXT | Day name |
| is_weekend | INTEGER | Is weekend |

**Primary Key:** ['date_key']

**Foreign Keys:** `[]`

**Source:** Corresponding processed CSV or derived dimension/fact dataset.


## Table: dim_fund

| Column Name | Data Type | Business Definition |
|---|---|---|
| fund_key | INTEGER | Fund key |
| amfi_code | INTEGER | Amfi code |
| fund_house | TEXT | Fund house |
| scheme_name | TEXT | Scheme name |
| category | TEXT | Category |
| sub_category | TEXT | Sub category |
| plan | TEXT | Plan |
| launch_date | TEXT | Launch date |
| benchmark | TEXT | Benchmark |
| expense_ratio_pct | REAL | Expense ratio pct |
| exit_load_pct | REAL | Exit load pct |
| min_sip_amount | REAL | Min sip amount |
| min_lumpsum_amount | REAL | Min lumpsum amount |
| fund_manager | TEXT | Fund manager |
| risk_category | TEXT | Risk category |
| sebi_category_code | TEXT | Sebi category code |

**Primary Key:** ['fund_key']

**Foreign Keys:** `[]`

**Source:** Corresponding processed CSV or derived dimension/fact dataset.


## Table: fact_aum

| Column Name | Data Type | Business Definition |
|---|---|---|
| aum_key | INTEGER | Aum key |
| fund_house | TEXT | Fund house |
| date_key | INTEGER | Date key |
| aum_lakh_crore | REAL | Aum lakh crore |
| aum_crore | REAL | Aum crore |
| num_schemes | INTEGER | Num schemes |

**Primary Key:** ['aum_key']

**Foreign Keys:** `[{'name': None, 'constrained_columns': ['date_key'], 'referred_schema': None, 'referred_table': 'dim_date', 'referred_columns': ['date_key'], 'options': {}}]`

**Source:** Corresponding processed CSV or derived dimension/fact dataset.


## Table: fact_nav

| Column Name | Data Type | Business Definition |
|---|---|---|
| nav_key | INTEGER | Nav key |
| fund_key | INTEGER | Fund key |
| date_key | INTEGER | Date key |
| nav | REAL | Nav |
| is_imputed_nav | INTEGER | Is imputed nav |

**Primary Key:** ['nav_key']

**Foreign Keys:** `[{'name': None, 'constrained_columns': ['fund_key'], 'referred_schema': None, 'referred_table': 'dim_fund', 'referred_columns': ['fund_key'], 'options': {}}, {'name': None, 'constrained_columns': ['date_key'], 'referred_schema': None, 'referred_table': 'dim_date', 'referred_columns': ['date_key'], 'options': {}}]`

**Source:** Corresponding processed CSV or derived dimension/fact dataset.


## Table: fact_performance

| Column Name | Data Type | Business Definition |
|---|---|---|
| performance_key | INTEGER | Performance key |
| fund_key | INTEGER | Fund key |
| return_1yr_pct | REAL | Return 1yr pct |
| return_3yr_pct | REAL | Return 3yr pct |
| return_5yr_pct | REAL | Return 5yr pct |
| benchmark_3yr_pct | REAL | Benchmark 3yr pct |
| alpha | REAL | Alpha |
| beta | REAL | Beta |
| sharpe_ratio | REAL | Sharpe ratio |
| sortino_ratio | REAL | Sortino ratio |
| std_dev_ann_pct | REAL | Std dev ann pct |
| max_drawdown_pct | REAL | Max drawdown pct |
| aum_crore | REAL | Aum crore |
| expense_ratio_pct | REAL | Expense ratio pct |
| morningstar_rating | INTEGER | Morningstar rating |
| risk_grade | TEXT | Risk grade |
| expense_ratio_valid | INTEGER | Expense ratio valid |
| return_anomaly | INTEGER | Return anomaly |
| risk_metric_anomaly | INTEGER | Risk metric anomaly |

**Primary Key:** ['performance_key']

**Foreign Keys:** `[{'name': None, 'constrained_columns': ['fund_key'], 'referred_schema': None, 'referred_table': 'dim_fund', 'referred_columns': ['fund_key'], 'options': {}}]`

**Source:** Corresponding processed CSV or derived dimension/fact dataset.


## Table: fact_transactions

| Column Name | Data Type | Business Definition |
|---|---|---|
| transaction_key | INTEGER | Transaction key |
| investor_id | TEXT | Investor id |
| fund_key | INTEGER | Fund key |
| date_key | INTEGER | Date key |
| transaction_type | TEXT | Transaction type |
| amount_inr | REAL | Amount inr |
| state | TEXT | State |
| city | TEXT | City |
| city_tier | TEXT | City tier |
| age_group | TEXT | Age group |
| gender | TEXT | Gender |
| annual_income_lakh | REAL | Annual income lakh |
| payment_mode | TEXT | Payment mode |
| kyc_status | TEXT | Kyc status |
| kyc_status_valid | INTEGER | Kyc status valid |
| transaction_type_valid | INTEGER | Transaction type valid |

**Primary Key:** ['transaction_key']

**Foreign Keys:** `[{'name': None, 'constrained_columns': ['fund_key'], 'referred_schema': None, 'referred_table': 'dim_fund', 'referred_columns': ['fund_key'], 'options': {}}, {'name': None, 'constrained_columns': ['date_key'], 'referred_schema': None, 'referred_table': 'dim_date', 'referred_columns': ['date_key'], 'options': {}}]`

**Source:** Corresponding processed CSV or derived dimension/fact dataset.


## Table: industry_folio_count

| Column Name | Data Type | Business Definition |
|---|---|---|
| month | TEXT | Month |
| total_folios_crore | FLOAT | Total folios crore |
| equity_folios_crore | FLOAT | Equity folios crore |
| debt_folios_crore | FLOAT | Debt folios crore |
| hybrid_folios_crore | FLOAT | Hybrid folios crore |
| others_folios_crore | FLOAT | Others folios crore |

**Primary Key:** []

**Foreign Keys:** `[]`

**Source:** Corresponding processed CSV or derived dimension/fact dataset.


## Table: monthly_sip_inflows

| Column Name | Data Type | Business Definition |
|---|---|---|
| month | TEXT | Month |
| sip_inflow_crore | BIGINT | Sip inflow crore |
| active_sip_accounts_crore | FLOAT | Active sip accounts crore |
| new_sip_accounts_lakh | FLOAT | New sip accounts lakh |
| sip_aum_lakh_crore | FLOAT | Sip aum lakh crore |
| yoy_growth_pct | FLOAT | Yoy growth pct |
| yoy_growth_missing | BOOLEAN | Yoy growth missing |

**Primary Key:** []

**Foreign Keys:** `[]`

**Source:** Corresponding processed CSV or derived dimension/fact dataset.


## Table: portfolio_holdings

| Column Name | Data Type | Business Definition |
|---|---|---|
| amfi_code | BIGINT | Amfi code |
| stock_symbol | TEXT | Stock symbol |
| stock_name | TEXT | Stock name |
| sector | TEXT | Sector |
| weight_pct | FLOAT | Weight pct |
| market_value_cr | FLOAT | Market value cr |
| current_price_inr | FLOAT | Current price inr |
| portfolio_date | TEXT | Portfolio date |

**Primary Key:** []

**Foreign Keys:** `[]`

**Source:** Corresponding processed CSV or derived dimension/fact dataset.
