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

 **Outside-course user testing (plan update):** I selected Alexandro Shelton, a former finance tutor of mine at Louisiana State University (LSU), to evaluate SettleIQ. His finance background makes him a relevant representative of the platform's intended audience. The objective of his testing was to assess the platform's usability, financial relevance, clarity of AI-generated insights, and effectiveness in investigating settlement and reconciliation exceptions.


## How to use it

**Live product:** [SettleIQ on Render](https://settleiq-esxa.onrender.com)

**Walkthrough video:** https://babson.webex.com/babson/ldr.php?RCID=9cb714621348eadf537c59d01244a0a4

SettleIQ is designed for financial operations and risk analysts who want to investigate unusual securities settlement activity. Use Market Risk to screen securities by estimated outstanding fails-to-deliver (FTD) value, enter a ticker to explore its history, and ask the AI Analyst for an evidence-based investigation report. Reconciliation lets users explore simulated digital securities exceptions, while Predictive ranks securities using an experimental model and a minimum exposure filter.

The Render free instance may take longer to open after inactivity. The application uses historical data through November 13, 2026, not live market data.

### Data and local setup

Source: [SEC Fails-to-Deliver Data](https://www.sec.gov/data-research/sec-markets-data/fails-deliver-data).

The Python [database builder](https://github.com/paulinatorres1/settleiq/blob/2572233/db/build.py) reads 45 published SEC ZIP files from `db/data/sec_downloads/`, cleans the records, and creates `data/settleiq.duckdb`. The resulting dataset contains 2,558,631 settlement observations and 23,151 unique security IDs from January 2, 2025 through November 13, 2026. Digital securities records are generated separately and are entirely fictional.

To run the product locally from the repository root:

```bash
uv sync --frozen
uv run python db/build.py
uv run marimo run app.py
```

For AI functionality, configure `OPENROUTER_API_KEY` with the authorized course key in a local `.env` file or the server environment. Never commit the key to GitHub. To inspect the notebook cells, run `uv run marimo edit app.py`.

## The person who tried it

I asked Alexandro Shelton, a former finance tutor of mine at Louisiana State University (LSU), to test SettleIQ. I selected him because of his finance background and his ability to evaluate the product from the perspective of a potential financial analyst.

Alexandro explored four areas of the platform:

- **Market Intelligence Overview:** He reviewed the historical SEC settlement data and the June 29, 2026 market anomaly, examining how the platform communicates unusual settlement activity.
- **Market Risk:** He investigated AAPL, identifying an estimated outstanding FTD value of USD 47.68 million, approximately 91.44 times its historical median.
- **AI Analyst:** He tested the AI's ability to interpret financial risk indicators and acknowledge the limitations of the available data.
- **Digital Asset Reconciliation:** He investigated transaction TX-072, identifying a discrepancy between 117 expected units and 92 recorded units, representing an affected simulated notional value of USD 2,125.

He asked the AI Analyst:

> "Analyze the current market environment and identify the securities presenting the greatest potential risk. Explain the key risk indicators, potential drivers, and what an investor or risk analyst should monitor."

The AI provided a numerical analysis of AAPL while acknowledging that it did not have sufficient information to perform a broader cross-security comparison. This was an important test because it demonstrated the model's ability to recognize the limitations of its supplied evidence.

Overall, Alexandro found the platform intuitive, logically organized, and relevant to financial operations. He particularly valued the ability to move from market-wide monitoring to individual security analysis and operational exception investigation.

His recommendations included deeper historical visualizations, automated risk alerts, cross-security comparisons, clearer missing-data labels, and enhanced exception management.

His feedback helped me identify opportunities to improve the platform's usability, transparency, and practical relevance to financial operations teams.

Based on Alexandro's feedback, I improved the reconciliation interface by replacing technical missing-data values such as NaN and None with the more intuitive label "No record." I also added an explanation of the AI Analyst's scope, clarifying that it investigates one security at a time and directing users to Market Risk for cross-security comparisons. These changes improved usability and transparency without altering the underlying financial calculations. His remaining recommendations will guide future development, particularly automated alerts, broader AI analysis, and exception management.

## How I know these numbers are right

I independently recalculated the latest estimated FTD value for AAPL on November 13, 2026. The SQL query sums the stored estimated exposure for the selected ticker and date. The verification cell retrieves the underlying security IDs, failed quantities and prices, then uses a Python loop to multiply quantity by price and sum the matching observations. It does not reuse the stored exposure column for the Python calculation.

| Verification | Result |
| --- | ---: |
| SQL calculation | USD 47,680,612.16 |
| Independent Python calculation | USD 47,680,612.16 |
| Absolute difference (rounded) | USD 0.00 |
| Result (tolerance below USD 0.01) | PASS |

The check is executable in the [verification cell in app.py](https://github.com/paulinatorres1/settleiq/blob/2572233/app.py#:~:text=REQUIRED%20VERIFICATION) (search for `REQUIRED VERIFICATION`). In the live application, choose Market Risk, enter AAPL in the Security Risk Explorer, and expand **Data integrity · independent Python vs. SQL check**. This check verifies the arithmetic and matching logic, not the accuracy of every SEC source record.

I also checked the historical market outlier on June 29, 2026 by querying the surrounding reporting dates. The estimated daily value was USD 4.04 billion on June 26, USD 435.23 billion on June 29, and USD 16.41 billion on June 30. I retained the source observations and added a chart annotation with external context, without treating the value as a realized loss or claiming a proven cause for every fail.

I also verified the integrity of the SQL join between the settlement_failures and securities tables. Before the join, the settlement_failures table contained 2,558,631 records. After joining both tables using security_id, the query returned exactly 2,558,631 records, with a difference of zero. This confirms that the join preserves the total record count without a net increase or decrease in observations.

## Your SQL join and your AI step

### SQL join

See the [Security Risk Explorer query cell](https://github.com/paulinatorres1/settleiq/blob/2572233/app.py#:~:text=REQUIRED%20SQL%20JOIN) (search for `REQUIRED SQL JOIN`). The query used in the product is:

```sql
SELECT CAST(f.settlement_date AS DATE) AS date, s.symbol,
       SUM(f.quantity_fails) AS failed_quantity,
       SUM(f.estimated_exposure) AS exposure
FROM settlement_failures f
JOIN securities s ON f.security_id = s.security_id
WHERE s.symbol = ? AND f.estimated_exposure IS NOT NULL
GROUP BY date, s.symbol ORDER BY date
```

The `securities` table identifies instruments by security ID (CUSIP), while `settlement_failures` contains their dated failure quantities, prices and estimated values. Joining on the security ID connects ticker information to settlement history. The `?` is filled with the ticker entered by the user, so changing the ticker changes the result without constructing SQL from raw input. Grouping by date produces the historical series used by the Security Risk Explorer. Rows without an estimated value are excluded from this priced-data view.

### AI step

See the [AI Risk Analyst cell](https://github.com/paulinatorres1/settleiq/blob/2572233/app.py#:~:text=REQUIRED%20AI%20STEP) (search for `REQUIRED AI STEP` or `_generate_report`).

When the analyst submits a ticker and investigation question, Python queries DuckDB for up to 21 recent priced daily observations and calculates the latest value, prior median and exposure multiple. The app sends this evidence and the question to the authorized DeepSeek model through OpenRouter, which generates an executive summary, risk indicators, suggested investigation steps and data limitations.

The AI is useful because it translates numerical results into an investigation memo instead of requiring an analyst to interpret every observation manually. SQL and Python perform the calculations; the AI explains them. The prompt restricts the model to supplied evidence and tells it not to invent figures or causes, treat estimated values as losses, or make investment recommendations. The app displays its database evidence alongside the report and warns users to verify the interpretation. The API key is stored outside the source code.

## The verification question

I did not accept the initial AI-generated OpenRouter integration as-is. The first implementation used a model that was blocked by the course workspace restrictions, returning HTTP 404. I queried the authorized model endpoint using the class key and found the permitted DeepSeek model (`deepseek/deepseek-v4.1-flash-1017`). After switching to it, I encountered a separate issue: the response contained no text, and Marimo could not render it.

I revised the request to use low reasoning effort, increased the token limit from 700 to 3,000, and added handling for empty responses and API errors. I also adjusted currency formatting so dollar signs would not be interpreted as math markup. I tested the revised code by generating an AAPL investigation report and comparing its reported latest value and median multiple with the database evidence: USD 47,680,612.16 and 91.44x. The revised report matched these values and acknowledged that the underlying data did not establish the cause of the failures.

The corrected implementation is in the [AI Risk Analyst cell](https://github.com/paulinatorres1/settleiq/blob/2572233/app.py#:~:text=REQUIRED%20AI%20STEP) in deployed [commit 2572233](https://github.com/paulinatorres1/settleiq/commit/2572233). This taught me to test AI-generated code against actual API behavior and independently calculated financial results, rather than assuming a successful response is correct.

## Going further

### Digital Asset Reconciliation Lab

I extended the product beyond historical SEC analysis by creating two fictional recordkeeping systems: a traditional securities register and a digital securities ledger. The simulation is reproducible using a fixed random seed and contains 100 expected transfers and 93 digital records. A [FULL OUTER JOIN](https://github.com/paulinatorres1/settleiq/blob/2572233/app.py#:~:text=GOING%20FURTHER) on transaction IDs retains transfers missing from either system. The application compares recipients and quantities, calculates affected notional values, and allows analysts to filter exceptions and investigate individual cases.

The reconciliation logic identified 75 matched expected transfers and 28 exceptions: 10 missing digital records, 8 ownership mismatches, 7 quantity mismatches, and 3 unexpected digital records. All five counts matched the simulation design. The expected-transfer match rate was 75%, and the total affected simulated notional value was USD 6,814,240. These are hypothetical values, not financial losses or actual KALYP records.

### Predictive Risk Intelligence

I also trained an experimental logistic regression model to rank securities by the likelihood of their average priced daily FTD value at least doubling in the next consecutive half-month, conditional on priced observations being available in both periods. I selected 200 frequently reported securities using 2025 data and constructed 8,552 labeled security-period observations. The features were average exposure, peak exposure, average failed quantity and number of priced reporting days. I trained on 2025 observations whose outcomes also fell in 2025, and evaluated on subsequent 2026 observations.

| Test metric | Result |
| --- | ---: |
| Accuracy | 76.9% |
| Majority-class baseline accuracy | 76.4% |
| ROC AUC | 0.628 |
| Precision | 54.4% |
| Recall | 13.9% |
| Average precision | 0.373 |
| No-skill average precision | 0.236 |

The model improves ranking over a no-skill baseline, but the modest AUC and low recall limit its practical reliability. I therefore present it as an experimental screening tool, not an automated risk decision or a prediction of individual settlement failures. The watchlist includes a financial materiality filter so that high relative model scores on economically small observations do not dominate the results. See the [machine learning cells](https://github.com/paulinatorres1/settleiq/blob/2572233/app.py#:~:text=Experimental%20ML%20dataset) (search for `Experimental ML dataset`). The historical data are published with a delay; this evaluation is a retrospective experiment, not a verified real-time forecasting backtest.
