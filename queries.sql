

-- QUERY 1: Top 5 Mutual Funds by AUM
SELECT
    f.scheme_name,
    f.fund_house,
    p.aum_crore
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
ORDER BY p.aum_crore DESC
LIMIT 5;


-- QUERY 2: Average NAV per Month
SELECT
    d.year,
    d.month,
    d.month_name,
    ROUND(AVG(n.nav), 2) AS average_nav
FROM fact_nav n
JOIN dim_date d ON n.date_key = d.date_key
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year, d.month;


-- QUERY 3: SIP Year-over-Year Growth
SELECT
    current.month,
    current.sip_inflow_crore AS current_sip_inflow,
    previous.sip_inflow_crore AS previous_year_inflow,
    ROUND(
        (current.sip_inflow_crore -
         previous.sip_inflow_crore) * 100.0 /
         NULLIF(previous.sip_inflow_crore, 0), 2
    ) AS calculated_yoy_growth_pct
FROM monthly_sip_inflows current
JOIN monthly_sip_inflows previous
    ON substr(current.month, 6, 2) = substr(previous.month, 6, 2)
    AND CAST(substr(current.month, 1, 4) AS INTEGER) =
        CAST(substr(previous.month, 1, 4) AS INTEGER) + 1
ORDER BY current.month;


-- QUERY 4: Transactions by State
SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount_inr
FROM fact_transactions
GROUP BY state
ORDER BY total_amount_inr DESC;


-- QUERY 5: Funds with Expense Ratio Below 1%
SELECT
    f.scheme_name,
    f.fund_house,
    p.expense_ratio_pct
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
WHERE p.expense_ratio_pct < 1
ORDER BY p.expense_ratio_pct ASC;


-- QUERY 6: Top 5 Funds by 3-Year Returns
SELECT
    f.scheme_name,
    p.return_3yr_pct
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
ORDER BY p.return_3yr_pct DESC
LIMIT 5;


-- QUERY 7: Fund Count by Risk Grade
SELECT
    risk_grade,
    COUNT(*) AS total_funds
FROM fact_performance
GROUP BY risk_grade
ORDER BY total_funds DESC;


-- QUERY 8: Monthly Category-wise Net Inflows
SELECT
    month,
    category,
    ROUND(SUM(net_inflow_crore), 2) AS total_net_inflow
FROM category_inflows
GROUP BY month, category
ORDER BY month, total_net_inflow DESC;


-- QUERY 9: Top 10 Portfolio Holdings by Market Value
SELECT
    stock_name,
    sector,
    ROUND(SUM(market_value_cr), 2) AS total_market_value_cr
FROM portfolio_holdings
GROUP BY stock_name, sector
ORDER BY total_market_value_cr DESC
LIMIT 10;


-- QUERY 10: Transactions by KYC Status
SELECT
    kyc_status,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_transaction_amount
FROM fact_transactions
GROUP BY kyc_status
ORDER BY total_transaction_amount DESC;

