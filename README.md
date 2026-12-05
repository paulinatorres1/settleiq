# SettleIQ – AI-Powered Securities Settlement Analytics

## The Plan

**Target User:** SettleIQ is a financial analytics application inspired by a fintech company focused on financial market infrastructure. The application is designed for financial operations and risk analysts who want to identify securities settlement inefficiencies. My test user will be [NAME], who is outside this course.

**User Experience:** The user will select a security and a date range. The application will display outstanding failed-to-deliver quantities, estimated dollar exposure, historical trends, and comparisons between securities through interactive tables and charts.

**Real Data:** The settlement_failures table will contain real historical data from the U.S. Securities and Exchange Commission (SEC). I will use Python to retrieve, clean, and load the publicly available Fails-to-Deliver dataset into a DuckDB database.

Data source: https://www.sec.gov/data-research/sec-markets-data/fails-deliver-data

**SQL Join:** The application will join the securities and settlement_failures tables through a shared security_id. This will allow users to analyze historical settlement failure balances and calculate estimated dollar exposure for individual securities.

**AI Integration:** The AI feature will interpret the SQL query results and generate explanations of settlement failure trends, unusual increases, and potential risks. This will help users identify patterns that require further investigation without presenting unverified causes as facts.

## How to use it

1. Open this folder in a terminal.
2. `uv sync`
3. `uv run marimo run <your-notebook>.py`, with the path to your notebook in place of `<your-notebook>.py`, angle brackets included.
