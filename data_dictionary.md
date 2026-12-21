
# Mutual Fund Analytics – Data Dictionary

## Project Overview
This project analyses mutual fund data using Python, Pandas, SQL and SQLite.

## 1. Cleaned Datasets

| File Name | Description |
|---|---|
| 01_fund_master_cleaned.csv | Mutual fund scheme details |
| 02_nav_history_cleaned.csv | Historical NAV records |
| 03_aum_by_fund_house_cleaned.csv | AUM by fund house |
| 04_monthly_sip_inflows_cleaned.csv | Monthly SIP inflows |
| 05_category_inflows_cleaned.csv | Category-wise net inflows |
| 06_industry_folio_count_cleaned.csv | Mutual fund industry folio counts |
| 07_scheme_performance_cleaned.csv | Scheme performance metrics |
| 08_investor_transactions_cleaned.csv | Investor transaction records |
| 09_portfolio_holdings_cleaned.csv | Mutual fund portfolio holdings |
| 10_benchmark_indices_cleaned.csv | Benchmark index values |

## 2. Database Tables

### dim_fund
Stores mutual fund scheme information.
Primary Key: amfi_code

### dim_date
Stores calendar information.
Primary Key: date_key

### fact_nav
Stores historical NAV values.
Primary Key: amfi_code, date_key

### fact_transactions
Stores investor transaction details.
Primary Key: transaction_id

### fact_performance
Stores mutual fund performance metrics.
Primary Key: amfi_code

### fact_aum
Stores fund-house-level AUM information.
Primary Key: date_key, fund_house

## 3. Data Cleaning

- Converted date columns into consistent date formats.
- Converted numeric columns into appropriate numeric types.
- Standardised transaction types and KYC statuses.
- Removed duplicate records.
- Checked NAV values greater than zero.
- Checked transaction amounts greater than zero.
- Validated expense ratios between 0.1% and 2.5%.
- Checked return anomalies.

## 4. SQL Analysis

Created and tested 10 analytical SQL queries:
1. Top 5 mutual funds by AUM.
2. Average NAV per month.
3. SIP year-over-year growth.
4. Transactions by state.
5. Funds with expense ratio below 1%.
6. Top 5 funds by 3-year returns.
7. Fund count by risk grade.
8. Monthly category-wise net inflows.
9. Top 10 portfolio holdings by market value.
10. Transactions by KYC status.

## 5. Tools Used

- Python
- Google Colab
- Pandas
- SQLAlchemy
- SQLite
- SQL
- GitHub

## 6. Source

Project datasets provided as part of the Bluestock Mutual Fund Analytics capstone.
