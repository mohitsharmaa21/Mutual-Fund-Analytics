# Mutual Fund Analytics

An end-to-end analytics project for evaluating Indian mutual fund performance, risk, investor behavior and portfolio concentration using Python, SQL, SQLite and Jupyter Notebook.

## Project objectives

- Build a repeatable ETL pipeline for mutual fund datasets.
- Organize cleaned data in a relational star-schema database.
- Evaluate historical returns and risk-adjusted fund performance.
- Analyze investor transactions, SIP continuity and portfolio concentration.
- Present analytical results through interactive dashboard visualizations.

## Technology stack

Python · Pandas · NumPy · SQL · SQLite · Jupyter Notebook · Plotly · Power BI (dashboard development)

## Data sources

The project combines 10 CSV datasets with historical NAV data retrieved through the MFAPI endpoint (`https://api.mfapi.in/mf/{scheme_code}`). Data domains include fund master information, NAV history, AUM, SIP inflows, category inflows, industry folio counts, scheme performance, investor transactions, portfolio holdings and benchmark indices.

## Analytics workflow

```text
Raw CSVs + NAV API
        ↓
Extraction and validation
        ↓
Cleaning and transformation
        ↓
SQLite star schema
        ↓
Exploratory data analysis
        ↓
Performance and advanced risk analytics
        ↓
Investor and portfolio analytics
        ↓
Dashboard and reporting
```

## Core analytical modules

### 1. ETL and database
- CSV ingestion and NAV retrieval.
- Data cleaning, date conversion and validation.
- SQLite database: `bluestock_mf.db`.
- Structured fund and transaction analytics.

### 2. Exploratory data analysis
- NAV trends and fund-house comparisons.
- AUM and SIP inflow trends.
- Investor transaction patterns.
- Category-level analysis.

### 3. Fund performance analytics
- Daily NAV returns.
- 1-, 3- and 5-year CAGR.
- Annualized volatility and Sharpe ratio.
- Sortino ratio and maximum drawdown.
- Alpha and beta relative to the selected benchmark.
- Fund performance scorecard (0–100).

### 4. Advanced analytics
- Historical Value at Risk (VaR) and Conditional VaR at 95%.
- Rolling 90-day Sharpe ratio.
- Investor cohort analysis.
- SIP continuity and potential at-risk investor identification (average transaction gap >35 days).
- Sector concentration using the Herfindahl–Hirschman Index (HHI).
- Risk-based fund ranking for low, moderate and high risk profiles.

### 5. Dashboard design
- Market overview: AUM, SIP inflows, folios and schemes.
- Fund performance: return versus volatility, with AUM as bubble size.
- Investor analytics: transaction amounts by geography and investor behavior.
- Risk analytics: fund-level risk and performance comparisons.
- Intended slicers: fund house, category and plan.

Dashboard implementation status should be checked against the latest project files before publication.

## Key reported findings

- Analytical scope: 40 mutual fund schemes.
- Reported peak monthly SIP inflow: ₹31,002 crore (December 2025).
- Reported SBI AUM: approximately ₹12.5 lakh crore.
- Performance evaluation includes both absolute returns and risk-adjusted metrics.

Figures are project-reported observations and should be interpreted with their dataset dates and units; they are not independently verified here.

## Notebook execution order

Open Jupyter from the project directory:

```bash
jupyter notebook
```

Suggested workflow:

1. `ETL_Pipeline.ipynb` — ingestion, cleaning and database preparation.
2. Performance and EDA notebooks — explore the data and compute fund metrics.
3. `Advanced_Analytics.ipynb` — risk, investor and portfolio analytics.
4. `Interactive_Dashboard.ipynb` — dashboard workflow.
5. `Final_Project_Validation.ipynb` — final checks.

Notebook names and paths should be matched to the repository's actual contents before running. Execute cells in order and retain the relative data/database paths expected by each notebook.

## Interpretation and limitations

- Historical performance does not guarantee future returns.
- CAGR depends on the available observation window.
- Risk-adjusted comparisons depend on benchmark selection and the risk-free rate assumption.
- Historical VaR and CVaR describe the observed return distribution, not guaranteed future losses.
- SIP gap thresholds are analytical heuristics, not confirmed investor churn.
- Fund rankings are educational analytical outputs, not personalized investment advice.

## Author

Mohit Sharma

Mutual Fund Analytics Internship Project · December 2026
