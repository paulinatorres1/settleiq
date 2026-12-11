# SettleIQ — Securities Settlement Risk & Digital Asset Intelligence

## The Plan

### 1. Product Overview

SettleIQ is an independent financial analytics platform designed to help financial operations and risk analysts monitor securities settlement failures, identify elevated financial exposure, and explore operational risks associated with tokenized securities.

The project combines real public financial-market data from the U.S. Securities and Exchange Commission (SEC) with analytical models and simulated digital securities transactions.

### 2. The Business Question

How can financial institutions use public securities market data and predictive analytics to identify potential settlement risks, prioritize securities requiring attention, and explore reconciliation challenges in tokenized securities workflows?

### 3. The Problem

Securities settlement involves multiple financial institutions, ownership records, and transaction-processing systems. Settlement failures and discrepancies between records can create operational complexity and financial exposure.

As financial markets explore tokenization, maintaining consistent ownership and transaction records across traditional and digital systems becomes increasingly important.

SettleIQ explores how data analytics can help financial operations teams identify and investigate these risks.

### 4. Data Sources

**Real data:**
- SEC Fails-to-Deliver (FTD) data.
- Security identifiers, tickers, descriptions, settlement dates, failed quantities, and estimated financial exposure.
- Public SEC issuer information where relevant.

**Simulated data:**
- Tokenized securities transactions.
- Digital ownership records.
- Traditional ownership registers.
- Simulated settlement and reconciliation exceptions.

Simulated records will be clearly distinguished from actual SEC data.

### 5. Analytical Approach

The project will use:

- Python and Pandas for data preparation and analysis.
- DuckDB and SQL for database management and querying.
- Exploratory data analysis to identify settlement patterns.
- Machine learning to classify securities with potentially elevated future FTD exposure.
- Data visualization to communicate financial exposure and operational risks.
- Simulated transaction analysis to demonstrate reconciliation exceptions in digital securities workflows.

### 6. Expected Product

SettleIQ will provide:

1. A market overview of securities settlement failures.
2. Historical settlement failure and financial exposure trends.
3. A ranking of securities by estimated financial exposure.
4. A predictive model identifying securities that may experience elevated FTD exposure in the next available SEC reporting period.
5. An interactive dashboard for investigating securities and their historical performance.
6. A simulated tokenized securities reconciliation module identifying discrepancies between digital and traditional ownership records.

### 7. Expected Users

Financial operations teams, securities settlement analysts, risk analysts, and financial institutions interested in understanding traditional and digital securities operations.

### 8. Project Limitations

SEC Fails-to-Deliver data provides aggregate market-level information and does not identify individual financial institutions, transaction counterparties, or the specific causes of settlement failures.

The tokenized securities component will use simulated transactions and will not represent actual KALYP transactions or institutional records.

SettleIQ is an independent educational prototype and is not affiliated with or endorsed by KALYP or the SEC.

### 9. Development Plan

1. Expand and organize historical SEC data.
2. Build the analytical database using DuckDB.
3. Develop SQL queries and financial exposure indicators.
4. Build and evaluate the predictive model.
5. Develop interactive financial analytics dashboards.
6. Create a simulated tokenized securities reconciliation module.
7. Deploy the application using Render.


## How to use it

[Open SettleIQ](https://settleiq-esxa.onrender.com)

SettleIQ helps financial operations and risk analysts explore
historical securities settlement failures and estimated financial
exposure using real SEC data.

### Run locally

1. Open the repository folder in a terminal.
2. Run `uv sync`.
3. Run `uv run python db/build.py`.
4. Run `uv run marimo run app.py`.

