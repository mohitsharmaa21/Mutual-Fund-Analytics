
-- ==========================================
-- Q1_Top_5_Funds_by_AUM
-- ==========================================


SELECT
    d.scheme_name,
    d.fund_house,
    p.aum_crore
FROM fact_performance p
JOIN dim_fund d
    ON p.fund_key = d.fund_key
ORDER BY p.aum_crore DESC
LIMIT 5;



-- ==========================================
-- Q2_Average_NAV_Per_Month
-- ==========================================


SELECT
    d.year,
    d.month,
    d.month_name,
    ROUND(AVG(n.nav), 4) AS average_nav
FROM fact_nav n
JOIN dim_date d
    ON n.date_key = d.date_key
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year, d.month;



-- ==========================================
-- Q3_SIP_Yearly_Growth
-- ==========================================


SELECT
    strftime('%Y', date(month)) AS year,
    ROUND(SUM(sip_inflow_crore), 2) AS total_sip_inflow
FROM monthly_sip_inflows
GROUP BY strftime('%Y', date(month))
ORDER BY year;



-- ==========================================
-- Q4_Transactions_By_State
-- ==========================================


SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;



-- ==========================================
-- Q5_Funds_Expense_Ratio_Below_1
-- ==========================================


SELECT
    d.scheme_name,
    d.fund_house,
    p.expense_ratio_pct
FROM fact_performance p
JOIN dim_fund d
    ON p.fund_key = d.fund_key
WHERE p.expense_ratio_pct < 1
ORDER BY p.expense_ratio_pct;



-- ==========================================
-- Q6_Transactions_By_Type
-- ==========================================


SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_amount DESC;



-- ==========================================
-- Q7_Category_Wise_Inflows
-- ==========================================


SELECT
    category,
    ROUND(SUM(net_inflow_crore), 2) AS total_inflow
FROM category_inflows
GROUP BY category
ORDER BY total_inflow DESC;



-- ==========================================
-- Q8_Top_10_Funds_By_Sharpe_Ratio
-- ==========================================


SELECT
    d.scheme_name,
    d.fund_house,
    p.sharpe_ratio
FROM fact_performance p
JOIN dim_fund d
    ON p.fund_key = d.fund_key
ORDER BY p.sharpe_ratio DESC
LIMIT 10;



-- ==========================================
-- Q9_Sector_Wise_Portfolio_Holdings
-- ==========================================


SELECT
    sector,
    COUNT(*) AS total_holdings,
    ROUND(SUM(market_value_cr), 2) AS total_market_value
FROM portfolio_holdings
GROUP BY sector
ORDER BY total_market_value DESC;



-- ==========================================
-- Q10_Benchmark_Index_Performance
-- ==========================================


SELECT
    index_name,
    MIN(close_value) AS minimum_close,
    MAX(close_value) AS maximum_close,
    ROUND(AVG(close_value), 2) AS average_close
FROM benchmark_indices
GROUP BY index_name
ORDER BY average_close DESC;


