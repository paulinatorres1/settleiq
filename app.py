import marimo

__generated_with = "0.25.1"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    SettleIQ – AI-Powered Securities Settlement Analytics
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    How can financial operations and risk analysts identify securities settlement inefficiencies, monitor failed-to-deliver securities, and understand their associated financial exposure using real SEC data?
    """)
    return


@app.cell
def _():

    import duckdb

    # Connect to our SEC database
    con = duckdb.connect(
        "data/settleiq.duckdb",
        read_only=True
    )

    # Show the available tables
    tables = con.execute("SHOW TABLES").df()

    con.close()

    tables
    return (duckdb,)


@app.cell
def _(duckdb):

    # Connect to the database
    con_schema = duckdb.connect(
        "data/settleiq.duckdb",
        read_only=True
    )

    # Inspect the columns in each table
    print("SECURITIES")
    print(con_schema.execute(
        "DESCRIBE securities"
    ).df().to_string(index=False))

    print("\nSETTLEMENT FAILURES")
    print(con_schema.execute(
        "DESCRIBE settlement_failures"
    ).df().to_string(index=False))

    print("\nSETTLEMENT FAILURES DETAIL")
    print(con_schema.execute(
        "DESCRIBE settlement_failures_detail"
    ).df().to_string(index=False))

    con_schema.close()
    return


@app.cell
def _(duckdb):

    # Connect to the database
    con_analysis = duckdb.connect(
        "data/settleiq.duckdb",
        read_only=True
    )

    # 1. Overall dataset statistics
    overview = con_analysis.execute("""
        SELECT
            COUNT(*) AS total_records,
            COUNT(DISTINCT security_id) AS total_securities,
            MIN(settlement_date) AS first_date,
            MAX(settlement_date) AS last_date,
            SUM(quantity_fails) AS total_quantity_failed,
            SUM(estimated_exposure) AS total_exposure
        FROM settlement_failures_detail
    """).df()

    # 2. Top 10 securities by financial exposure
    top_securities = con_analysis.execute("""
        SELECT
            security_id,
            symbol,
            description,
            COUNT(*) AS failure_records,
            SUM(quantity_fails) AS total_quantity_failed,
            SUM(estimated_exposure) AS total_exposure
        FROM settlement_failures_detail
        GROUP BY security_id, symbol, description
        ORDER BY total_exposure DESC
        LIMIT 10
    """).df()

    con_analysis.close()

    # Display results
    print("DATASET OVERVIEW")
    print(overview.to_string(index=False))

    print("\nTOP 10 SECURITIES BY FINANCIAL EXPOSURE")
    print(top_securities.to_string(index=False))
    return (top_securities,)


@app.cell
def _(duckdb):

    # Connect to the database
    daily_con = duckdb.connect(
        "data/settleiq.duckdb",
        read_only=True
    )

    # Calculate daily settlement failure statistics
    daily_trend = daily_con.execute("""
        SELECT
            CAST(settlement_date AS DATE) AS date,
            COUNT(*) AS failure_records,
            SUM(quantity_fails) AS failed_quantity,
            SUM(estimated_exposure) AS daily_exposure
        FROM settlement_failures_detail
        GROUP BY CAST(settlement_date AS DATE)
        ORDER BY date
    """).df()

    daily_con.close()

    # Display results
    daily_trend
    return (daily_trend,)


@app.cell
def _(daily_trend):

    import altair as alt

    # Prepare the data for visualization
    daily_chart_data = daily_trend.copy()

    # Convert exposure into billions
    daily_chart_data["exposure_billions"] = (
        daily_chart_data["daily_exposure"] / 1_000_000_000
    )

    # Create the chart
    daily_exposure_chart = (
        alt.Chart(daily_chart_data)
        .mark_line(point=True)
        .encode(
            x=alt.X(
                "date:T",
                title="Settlement Date",
                axis=alt.Axis(format="%b %d")
            ),
            y=alt.Y(
                "exposure_billions:Q",
                title="Estimated Exposure ($ Billions)"
            ),
            tooltip=[
                alt.Tooltip("date:T", title="Date"),
                alt.Tooltip(
                    "exposure_billions:Q",
                    title="Exposure ($B)",
                    format=".2f"
                ),
                alt.Tooltip(
                    "failure_records:Q",
                    title="Failure Records",
                    format=","
                )
            ]
        )
        .properties(
            title="Daily Settlement Failure Exposure",
            height=350
        )
        .interactive()
    )

    daily_exposure_chart
    return (alt,)


@app.cell
def _(alt, top_securities):

    # Prepare the top 10 securities data
    top_security_chart_data = top_securities.copy()

    # Convert exposure into billions
    top_security_chart_data["exposure_billions"] = (
        top_security_chart_data["total_exposure"] / 1_000_000_000
    )

    # Create a horizontal bar chart
    top_security_chart = (
        alt.Chart(top_security_chart_data)
        .mark_bar()
        .encode(
            x=alt.X(
                "exposure_billions:Q",
                title="Estimated Exposure ($ Billions)"
            ),
            y=alt.Y(
                "symbol:N",
                sort="-x",
                title="Security"
            ),
            tooltip=[
                "symbol",
                "description",
                "failure_records",
                alt.Tooltip(
                    "exposure_billions:Q",
                    title="Exposure ($B)",
                    format=".2f"
                )
            ]
        )
        .properties(
            title="Top 10 Securities by Financial Exposure",
            width=650,
            height=350
        )
        .interactive()
    )

    top_security_chart
    return


@app.cell
def _(mo):

    ticker_search = mo.ui.text(
        value="QQQ",
        label="Enter a security ticker",
        placeholder="e.g. AAPL, SPY, NVDA"
    )

    mo.vstack([
        mo.md("## Security Risk Explorer"),
        mo.md("Investigate historical settlement failures for a selected security."),
        ticker_search
    ])
    return (ticker_search,)


@app.cell
def _(duckdb, ticker_search):

    # Connect to the database
    with duckdb.connect(
        "data/settleiq.duckdb",
        read_only=True
    ) as explorer_con:

        security_history = explorer_con.execute("""
            SELECT
                CAST(f.settlement_date AS DATE) AS date,
                s.symbol,
                SUM(f.quantity_fails) AS failed_quantity,
                SUM(f.estimated_exposure) AS exposure
            FROM settlement_failures f
            JOIN securities s
                ON f.security_id = s.security_id
            WHERE s.symbol = ?
            GROUP BY date, s.symbol
            ORDER BY date
        """, [ticker_search.value.strip().upper()]).df()

    return (security_history,)


@app.cell
def _(mo, security_history, ticker_search):

    # Prepare the selected security's historical data
    risk_history = security_history.dropna(
        subset=["exposure"]
    ).sort_values("date").copy()

    if risk_history.empty:

        risk_panel = mo.md(
            "No priced settlement failure records found for this ticker."
        )

    else:

        # Most recent reported exposure with a price
        risk_latest = risk_history.iloc[-1]
        risk_exposure = risk_latest["exposure"]

        # Historical baseline: previous 20 reported days
        risk_previous = risk_history.iloc[:-1].tail(20)
        risk_baseline = risk_previous["exposure"].median()

        # Compare latest exposure with historical exposure
        if len(risk_previous) >= 5 and risk_baseline > 0:

            risk_multiple = risk_exposure / risk_baseline

            if risk_multiple >= 2:
                risk_level = "🔴 High Priority"

            elif risk_multiple >= 1.25:
                risk_level = "🟠 Elevated"

            else:
                risk_level = "🟢 Normal Range"

            risk_change = (risk_multiple - 1) * 100

            risk_message = (
                f"Latest reported exposure is "
                f"{risk_multiple:.2f} times its historical baseline."
            )

            risk_baseline_text = f"${risk_baseline:,.0f}"
            risk_multiple_text = f"{risk_multiple:.2f}x"
            risk_change_text = f"{risk_change:+.1f}%"

        else:

            risk_level = "Insufficient historical data"
            risk_message = "A reliable comparison cannot be calculated."
            risk_baseline_text = "N/A"
            risk_multiple_text = "N/A"
            risk_change_text = "N/A"

        # Display financial indicators
        risk_panel = mo.vstack([
            mo.md(f"## {ticker_search.value.upper()} | Risk Intelligence"),

            mo.md(f"### {risk_level}"),

            mo.hstack([
                mo.md(
                    f"**Latest reported exposure**\n\n"
                    f"## ${risk_exposure:,.0f}"
                ),
                mo.md(
                    f"**Historical median**\n\n"
                    f"## {risk_baseline_text}"
                )
            ]),

            mo.hstack([
                mo.md(
                    f"**Exposure multiplier**\n\n"
                    f"## {risk_multiple_text}"
                ),
                mo.md(
                    f"**Change from baseline**\n\n"
                    f"## {risk_change_text}"
                )
            ]),

            mo.md(
                f"**Latest priced reporting date:** "
                f"{risk_latest['date'].strftime('%B %d, %Y')}"
            ),

            mo.md(f"**Analyst insight:** {risk_message}")
        ])

    risk_panel
    return (risk_history,)


@app.cell
def _(alt, mo, risk_history):

    # Prepare exposure data in millions of dollars
    risk_chart_data = risk_history.copy()

    risk_chart_data["exposure_millions"] = (
        risk_chart_data["exposure"] / 1_000_000
    )

    # Create historical exposure chart
    security_risk_chart = (
        alt.Chart(risk_chart_data)
        .mark_line(color="#2563EB", point=True)
        .encode(
            x=alt.X(
                "date:T",
                title="Settlement Date"
            ),
            y=alt.Y(
                "exposure_millions:Q",
                title="Estimated Exposure ($M)"
            ),
            tooltip=[
                alt.Tooltip("date:T", title="Date"),
                alt.Tooltip("symbol:N", title="Security"),
                alt.Tooltip(
                    "failed_quantity:Q",
                    title="Outstanding Failed Quantity",
                    format=",.0f"
                ),
                alt.Tooltip(
                    "exposure_millions:Q",
                    title="Exposure ($M)",
                    format=",.2f"
                )
            ]
        )
        .properties(
            title="Historical Settlement Exposure",
            width="container",
            height=350
        )
        .interactive()
    )

    if risk_chart_data.empty:
        mo.md("No historical exposure available.")
    else:
        security_risk_chart
    return


@app.cell
def _(mo):

    scanner_minimum = mo.ui.slider(
        start=0,
        stop=100,
        step=5,
        value=5,
        label="Minimum estimated exposure ($ millions)",
        show_value=True
    )

    mo.vstack([
        mo.md("## Market Risk Scanner"),
        mo.md(
            "Identify securities with unusually elevated "
            "settlement failure exposure that may warrant investigation."
        ),
        scanner_minimum
    ])
    return (scanner_minimum,)


@app.cell
def _(duckdb, mo, scanner_minimum):

    with duckdb.connect(
        "data/settleiq.duckdb",
        read_only=True
    ) as scanner_con:

        scanner_results = scanner_con.execute("""
            WITH latest_date AS (
                SELECT MAX(settlement_date) AS as_of
                FROM settlement_failures
            ),

            daily AS (
                SELECT
                    security_id,
                    settlement_date,
                    SUM(estimated_exposure) AS exposure
                FROM settlement_failures
                WHERE settlement_date >= (
                    SELECT as_of - INTERVAL '90 days'
                    FROM latest_date
                )
                AND estimated_exposure IS NOT NULL
                GROUP BY security_id, settlement_date
            ),

            ranked AS (
                SELECT
                    *,
                    ROW_NUMBER() OVER (
                        PARTITION BY security_id
                        ORDER BY settlement_date DESC
                    ) AS day_rank
                FROM daily
            ),

            metrics AS (
                SELECT
                    security_id,

                    MAX(settlement_date) AS latest_reported_date,

                    MAX(exposure) FILTER (
                        WHERE day_rank = 1
                    ) AS latest_exposure,

                    MEDIAN(exposure) FILTER (
                        WHERE day_rank BETWEEN 2 AND 21
                    ) AS historical_median,

                    COUNT(*) FILTER (
                        WHERE day_rank BETWEEN 2 AND 21
                    ) AS historical_days

                FROM ranked
                GROUP BY security_id
            ),

            scored AS (
                SELECT
                    *,
                    latest_exposure /
                        NULLIF(historical_median, 0)
                        AS exposure_multiple
                FROM metrics
                WHERE historical_days >= 5
                AND historical_median > 0
            )

            SELECT
                s.symbol,
                s.description,
                r.security_id,
                r.latest_reported_date,
                ROUND(r.latest_exposure, 2) AS latest_exposure,
                ROUND(r.historical_median, 2) AS historical_median,
                ROUND(r.exposure_multiple, 2) AS exposure_multiple,
                r.historical_days,

                CASE
                    WHEN r.exposure_multiple >= 2
                        THEN 'High'
                    ELSE 'Elevated'
                END AS priority

            FROM scored r
            JOIN securities s
                ON r.security_id = s.security_id

            WHERE r.latest_reported_date = (
                SELECT as_of FROM latest_date
            )
            AND r.latest_exposure >= ?
            AND r.exposure_multiple >= 1.25

            ORDER BY r.latest_exposure DESC
            LIMIT 20

        """, [scanner_minimum.value * 1_000_000]).df()

    mo.ui.table(scanner_results)
    return


@app.cell
def _(mo):

    ai_form = mo.md("""
    ## AI Risk Analyst

    Ask a question about a security's historical
    settlement failures and estimated financial exposure.

    **Security ticker**

    {ticker}

    **Your question**

    {question}
    """).batch(
        ticker=mo.ui.text(value="SOXL"),

        question=mo.ui.text_area(
            value="Why should this security be investigated?",
            full_width=True
        )
    ).form(
        submit_button_label="Generate Intelligence Report"
    )

    ai_form
    return (ai_form,)


@app.cell
def _(ai_form, duckdb, mo):

    import os
    import requests
    from dotenv import load_dotenv

    load_dotenv()

    # Wait until the analyst submits a question
    mo.stop(
        ai_form.value is None,
        mo.md("Submit a question to generate an intelligence report.")
    )

    ai_ticker = ai_form.value["ticker"].strip().upper()
    ai_question = ai_form.value["question"].strip()

    mo.stop(
        not ai_ticker or not ai_question,
        mo.md("Enter a ticker and a question.")
    )

    # Retrieve historical data for the selected security
    with duckdb.connect(
        "data/settleiq.duckdb",
        read_only=True
    ) as ai_con:

        ai_data = ai_con.execute("""
            SELECT
                CAST(f.settlement_date AS DATE) AS date,
                SUM(f.quantity_fails) AS failed_quantity,
                SUM(f.estimated_exposure) AS exposure
            FROM settlement_failures f
            JOIN securities s
                ON f.security_id = s.security_id
            WHERE s.symbol = ?
            AND f.estimated_exposure IS NOT NULL
            GROUP BY date
            ORDER BY date DESC
            LIMIT 21
        """, [ai_ticker]).df()

    mo.stop(
        ai_data.empty,
        mo.md("No priced SEC records found for this ticker.")
    )

    # Calculate financial indicators
    ai_latest = ai_data.iloc[0]["exposure"]

    ai_baseline = ai_data.iloc[1:]["exposure"].median()

    ai_multiple = (
        round(ai_latest / ai_baseline, 2)
        if len(ai_data) >= 6 and ai_baseline > 0
        else "Insufficient historical data"
    )

    # Prepare the information for the AI model
    ai_context = f"""
    Security: {ai_ticker}
    Latest priced reporting date: {ai_data.iloc[0]['date']}
    Latest estimated exposure: ${ai_latest:,.2f}
    Median of previous reported days: ${ai_baseline:,.2f}
    Exposure multiplier: {ai_multiple}

    Recent SEC observations:
    {ai_data.to_string(index=False)}

    Analyst question:
    {ai_question}
    """

    ai_key = os.getenv("OPENROUTER_API_KEY")

    mo.stop(
        not ai_key,
        mo.md("OpenRouter API key is not configured.")
    )

    # Send the financial information to OpenRouter
    try:
        ai_response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {ai_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "deepseek/deepseek-v4.1-flash-1017",
                "messages": [
                    {
                        "role": "system",
                        "content": """
    You are a securities settlement operations analyst.

    Analyze only the supplied SEC data.

    Structure your response into:
    1. Executive Summary
    2. Key Risk Indicators
    3. Recommended Investigation
    4. Data Limitations

    Be concise and professional.
    Do not invent financial information or claim to know
    the cause of a settlement failure.
    Outstanding FTD exposure is not an actual financial loss.
    Do not provide investment recommendations.
    """
                    },
                    {
                        "role": "user",
                        "content": ai_context
                    }
                ],
                "temperature": 0.2,
                "reasoning": {"effort": "low"},
                "max_tokens": 3000
            },
            timeout=120
        )

        ai_response.raise_for_status()

        ai_result = ai_response.json()["choices"][0]

        ai_report = ai_result["message"]["content"]

        # Handle empty AI responses
        if not ai_report:
            ai_report = (
                "The AI returned an empty report. "
                f"Finish reason: {ai_result.get('finish_reason')}. "
                "Please try again."
            )

    except requests.HTTPError as e:
        ai_report = (
            f"OpenRouter HTTP error: {e.response.status_code}\n\n"
            f"{e.response.text}"
        )

    except (requests.RequestException, KeyError, IndexError, ValueError) as e:
        ai_report = f"Error type: {type(e).__name__}"

    mo.md(ai_report.replace("$", "USD "))
    return


@app.cell
def _(X, duckdb, mo, risk_history, ticker_search):

    # Verify that the Python and SQL calculations agree

    mo.stop(
        risk_history.empty,
        mo.md("Select a security with available data.")
    )

    verification_date = risk_history.iloc[-1]["date"].date()

    verification_sql = risk_history.iloc[-1]["exposure"]

    with duckdb.connect(
        "data/settleiq.duckdb",
        read_only=True
    ) as verification_con:

        # Find security identifiers for the selected ticker
        verification_ids = verification_con.execute("""
            SELECT security_id
            FROM securities
            WHERE symbol = ?
        """, [ticker_search.value.strip().upper()]).fetchall()

        # Retrieve the original daily observations
        verification_rows = verification_con.execute("""
            SELECT security_id, quantity_fails, price
            FROM settlement_failures
            WHERE CAST(settlement_date AS DATE) = ?
        """, [verification_date]).fetchall()

    # Create a list of matching security IDs
    verification_ids = [row[0] for row in verification_ids]

    # Independently calculate exposure using Python
    verification_python = 0

    for security, quantity, price in verification_rows:
        if security in verification_ids and price is not None:
            verification_python += quantity * price

    # Compare both calculations
    verification_difference = abs(
        verification_python - verification_sql
    )

    verification_status = (
        "PASS" if verification_difference < 0.01 else "FAIL"
    )

    mo.md(f"""
    ## Data Verification

    - **Security:** {ticker_search.value.upper()}
    - **Date:** {verification_date}
    - **SQL calculation:** USD {verification_sql:,.2f}
    - **Python calculation:** USD {verification_python:,.2f}
    - **Difference:** USD {verification_difference:,.2f}
    - **Verification result:** {verification_status}
    """)
    X
    return


@app.cell
def _(duckdb, mo):

    # Compare traditional and digital securities records

    with duckdb.connect(
        "data/settleiq.duckdb",
        read_only=True
    ) as recon_con:

        reconciliation_results = recon_con.execute("""
            WITH compared AS (
                SELECT
                    COALESCE(
                        t.transaction_id,
                        d.transaction_id
                    ) AS transaction_id,

                    COALESCE(t.asset, d.asset) AS asset,

                    t.expected_owner,
                    d.recorded_owner,

                    t.expected_quantity,
                    d.recorded_quantity,

                    CASE
                        WHEN t.transaction_id IS NULL
                            THEN 'Unexpected digital record'

                        WHEN d.transaction_id IS NULL
                            THEN 'Missing digital record'

                        WHEN t.expected_owner != d.recorded_owner
                            THEN 'Ownership mismatch'

                        WHEN t.expected_quantity != d.recorded_quantity
                            THEN 'Quantity mismatch'

                        ELSE 'Matched'
                    END AS status

                FROM simulated_traditional_register t

                FULL OUTER JOIN simulated_digital_ledger d
                    ON t.transaction_id = d.transaction_id
            ),

            asset_prices AS (
                SELECT
                    asset,
                    MAX(reference_price) AS reference_price
                FROM simulated_traditional_register
                GROUP BY asset
            )

            SELECT
                c.*,
                p.reference_price,

                CASE
                    WHEN status = 'Missing digital record'
                        THEN expected_quantity * reference_price

                    WHEN status = 'Unexpected digital record'
                        THEN recorded_quantity * reference_price

                    WHEN status = 'Ownership mismatch'
                        THEN expected_quantity * reference_price

                    WHEN status = 'Quantity mismatch'
                        THEN ABS(
                            expected_quantity - recorded_quantity
                        ) * reference_price

                    ELSE 0
                END AS estimated_exception_value

            FROM compared c

            LEFT JOIN asset_prices p
                ON c.asset = p.asset

            ORDER BY estimated_exception_value DESC

        """).df()

    mo.ui.table(reconciliation_results)

    return (reconciliation_results,)


@app.cell
def _(mo, reconciliation_results):

    # Calculate reconciliation performance indicators

    recon_total = len(reconciliation_results)

    recon_matched = (
        reconciliation_results["status"] == "Matched"
    ).sum()

    recon_exceptions = recon_total - recon_matched

    recon_expected = (
        reconciliation_results["expected_quantity"].notna()
    ).sum()

    recon_match_rate = (
        recon_matched / recon_expected
    ) * 100

    recon_total_value = reconciliation_results[
        "estimated_exception_value"
    ].sum()

    mo.vstack([

        mo.md("# Digital Asset Reconciliation Lab"),

        mo.md(
            "**SIMULATION:** This module uses fictional securities "
            "and institutional transaction records."
        ),

        mo.hstack([

            mo.md(
                f"**Expected transfers**\n\n"
                f"## {recon_expected:,}"
            ),

            mo.md(
                f"**Reconciliation rate**\n\n"
                f"## {recon_match_rate:.1f}%"
            ),

            mo.md(
                f"**Operational exceptions**\n\n"
                f"## {recon_exceptions:,}"
            ),

            mo.md(
                f"**Exception value**\n\n"
                f"## USD {recon_total_value:,.0f}"
            )

        ], widths="equal")
    ])

    return


@app.cell
def _(mo):

    recon_filter = mo.ui.dropdown(
        options=[
            "Exceptions only",
            "All transactions",
            "Matched",
            "Missing digital record",
            "Unexpected digital record",
            "Ownership mismatch",
            "Quantity mismatch"
        ],
        value="Exceptions only",
        label="Filter by reconciliation status"
    )

    recon_filter

    return (recon_filter,)


@app.cell
def _(mo, recon_filter, reconciliation_results):

    # Filter reconciliation results

    if recon_filter.value == "All transactions":

        recon_filtered = reconciliation_results.copy()

    elif recon_filter.value == "Exceptions only":

        recon_filtered = reconciliation_results[
            reconciliation_results["status"] != "Matched"
        ].copy()

    else:

        recon_filtered = reconciliation_results[
            reconciliation_results["status"] == recon_filter.value
        ].copy()

    mo.vstack([
        mo.md(f"### {len(recon_filtered)} transactions found"),
        mo.ui.table(recon_filtered)
    ])

    return


@app.cell
def _(reconciliation_results):

    recon_counts = reconciliation_results[
        "status"
    ].value_counts()

    recon_counts

    return


@app.cell
def _(mo, reconciliation_results):

    # Identify transactions requiring investigation

    recon_exception_ids = reconciliation_results.loc[
        reconciliation_results["status"] != "Matched",
        "transaction_id"
    ].tolist()

    recon_selector = mo.ui.dropdown(
        options=recon_exception_ids,
        value=recon_exception_ids[0],
        label="Select a transaction to investigate"
    )

    mo.vstack([
        mo.md("## Operational Exception Investigator"),
        mo.md(
            "Investigate discrepancies between traditional "
            "and digital securities records."
        ),
        recon_selector
    ])

    return (recon_selector,)


@app.cell
def _(mo, recon_selector, reconciliation_results):

    import pandas as _recon_pd

    # Retrieve the selected transaction
    recon_case = reconciliation_results[
        reconciliation_results["transaction_id"]
        == recon_selector.value
    ].iloc[0]

    # Suggested actions for each exception type
    recon_actions = {
        "Missing digital record":
            "Check whether the expected transfer was submitted "
            "to the digital ledger and confirm its processing status.",

        "Unexpected digital record":
            "Verify the authorization and origin of the digital "
            "transfer against the traditional register.",

        "Ownership mismatch":
            "Compare the recorded recipient with the authorized "
            "transfer instructions before approving reconciliation.",

        "Quantity mismatch":
            "Compare quantities across both systems and "
            "investigate the outstanding difference."
    }

    # Format missing records
    def _format_record(value):
        if _recon_pd.isna(value):
            return "Record unavailable"
        return str(value)


    # Display the investigation report
    mo.vstack([

        mo.md(
            f"## Investigation: {recon_case['transaction_id']}"
        ),

        mo.md(
            f"**Asset:** {recon_case['asset']}  \n"
            f"**Exception:** {recon_case['status']}"
        ),

        mo.hstack([

            mo.md(f"""
    ### Traditional Register

    **Expected recipient:**
    {_format_record(recon_case['expected_owner'])}

    **Expected quantity:**
    {_format_record(recon_case['expected_quantity'])}
    """),

            mo.md(f"""
    ### Digital Ledger

    **Recorded recipient:**
    {_format_record(recon_case['recorded_owner'])}

    **Recorded quantity:**
    {_format_record(recon_case['recorded_quantity'])}
    """)

        ]),

        mo.md(
            f"### Estimated Exception Value\n"
            f"## USD {recon_case['estimated_exception_value']:,.2f}"
        ),

        mo.md("### Recommended Investigation"),

        mo.md(recon_actions[recon_case["status"]]),

        mo.md(
            "*Simulated transaction. Estimated exception value "
            "does not represent an actual financial loss.*"
        )
    ])

    return


@app.cell
def _(duckdb):

    # Prepare historical observations for machine learning

    with duckdb.connect(
        "data/settleiq.duckdb",
        read_only=True
    ) as ml_con:

        ml_periods = ml_con.execute("""
            WITH selected_securities AS (
                SELECT security_id
                FROM settlement_failures
                WHERE YEAR(settlement_date) = 2025
                GROUP BY security_id
                ORDER BY COUNT(*) DESC, security_id
                LIMIT 200
            ),

            daily_data AS (
                SELECT
                    security_id,
                    settlement_date,
                    SUM(quantity_fails) AS quantity,
                    SUM(estimated_exposure) AS exposure

                FROM settlement_failures

                WHERE security_id IN (
                    SELECT security_id
                    FROM selected_securities
                )
                AND estimated_exposure IS NOT NULL

                GROUP BY security_id, settlement_date
            )

            SELECT
                security_id,

                YEAR(settlement_date) * 24
                + (MONTH(settlement_date) - 1) * 2
                + CASE
                    WHEN DAY(settlement_date) > 15
                    THEN 1 ELSE 0
                  END AS period_id,

                AVG(exposure) AS average_exposure,
                MAX(exposure) AS peak_exposure,
                AVG(quantity) AS average_failed_quantity,
                COUNT(*) AS reported_days

            FROM daily_data

            GROUP BY security_id, period_id

            ORDER BY security_id, period_id

        """).df()

    ml_periods.head(10)

    return (ml_periods,)


@app.cell
def _(ml_periods, mo):

    # Identify the following reporting period

    ml_periods["next_exposure"] = (
        ml_periods.groupby("security_id")[
            "average_exposure"
        ].shift(-1)
    )

    ml_periods["next_period"] = (
        ml_periods.groupby("security_id")[
            "period_id"
        ].shift(-1)
    )

    # Keep observations with a consecutive future period

    ml_dataset = ml_periods[
        (
            ml_periods["next_period"]
            == ml_periods["period_id"] + 1
        )
        & (ml_periods["average_exposure"] > 0)
    ].copy()

    # Target: exposure doubles in the next period

    ml_dataset["high_future_exposure"] = (
        ml_dataset["next_exposure"]
        >= 2 * ml_dataset["average_exposure"]
    ).astype(int)

    mo.md(f"""
    ## Predictive Model — Dataset Preparation

    - **Securities:** {ml_dataset["security_id"].nunique():,}
    - **Training and evaluation observations:** {len(ml_dataset):,}
    - **Elevated future exposure cases:** {ml_dataset["high_future_exposure"].sum():,}
    - **Positive class percentage:** {ml_dataset["high_future_exposure"].mean():.2%}
    """)

    return (ml_dataset,)


@app.cell
def _(ml_dataset, mo):

    # Define the variables used to make predictions

    ml_features = [
        "average_exposure",
        "peak_exposure",
        "average_failed_quantity",
        "reported_days"
    ]

    # January 2026 is our testing cutoff
    ml_cutoff = 2026 * 24

    # Training observations and their outcomes belong to 2025
    ml_train = ml_dataset[
        ml_dataset["next_period"] < ml_cutoff
    ].copy()

    # Test on later observations from 2026
    ml_test = ml_dataset[
        ml_dataset["period_id"] >= ml_cutoff
    ].copy()

    # Separate features and target variables
    ml_X_train = ml_train[ml_features]
    ml_y_train = ml_train["high_future_exposure"]

    ml_X_test = ml_test[ml_features]
    ml_y_test = ml_test["high_future_exposure"]

    mo.md(f"""
    ## Model Training and Testing

    - **Training observations:** {len(ml_train):,}
    - **Testing observations:** {len(ml_test):,}
    - **Training positive rate:** {ml_y_train.mean():.2%}
    - **Testing positive rate:** {ml_y_test.mean():.2%}
    """)

    return ml_X_test, ml_X_train, ml_features, ml_y_test, ml_y_train


@app.cell
def _(ml_X_test, ml_X_train, ml_y_train, mo):

    from sklearn.linear_model import LogisticRegression
    from sklearn.preprocessing import StandardScaler
    from sklearn.pipeline import make_pipeline
    import numpy as ml_np

    # Reduce the influence of extremely large financial values
    ml_X_train_log = ml_np.log1p(ml_X_train)
    ml_X_test_log = ml_np.log1p(ml_X_test)

    # Standardize features and train the model
    ml_model = make_pipeline(
        StandardScaler(),
        LogisticRegression(
            max_iter=1000,
            random_state=42
        )
    )

    ml_model.fit(ml_X_train_log, ml_y_train)

    # Generate predictions for unseen observations
    ml_predictions = ml_model.predict(ml_X_test_log)

    ml_probabilities = ml_model.predict_proba(
        ml_X_test_log
    )[:, 1]

    mo.md("### Logistic Regression model trained successfully.")

    return ml_model, ml_np, ml_predictions, ml_probabilities


@app.cell
def _(ml_predictions, ml_probabilities, ml_y_test, ml_y_train, mo):

    from sklearn.metrics import (
        accuracy_score,
        precision_score,
        recall_score,
        f1_score,
        roc_auc_score,
        average_precision_score
    )

    # Evaluate model performance
    ml_accuracy = accuracy_score(
        ml_y_test, ml_predictions
    )

    ml_precision = precision_score(
        ml_y_test, ml_predictions, zero_division=0
    )

    ml_recall = recall_score(
        ml_y_test, ml_predictions, zero_division=0
    )

    ml_f1 = f1_score(
        ml_y_test, ml_predictions, zero_division=0
    )

    ml_auc = roc_auc_score(
        ml_y_test, ml_probabilities
    )

    ml_ap = average_precision_score(
        ml_y_test, ml_probabilities
    )

    # Baseline: always predict the training majority class
    ml_majority = ml_y_train.mode().iloc[0]

    ml_baseline = (
        ml_y_test == ml_majority
    ).mean()

    mo.vstack([

        mo.md("## Predictive Risk Intelligence"),

        mo.hstack([

            mo.md(
                f"**Model Accuracy**\n\n"
                f"## {ml_accuracy:.1%}"
            ),

            mo.md(
                f"**Baseline Accuracy**\n\n"
                f"## {ml_baseline:.1%}"
            ),

            mo.md(
                f"**ROC AUC**\n\n"
                f"## {ml_auc:.3f}"
            )

        ], widths="equal"),

        mo.hstack([

            mo.md(
                f"**Precision**\n\n"
                f"## {ml_precision:.1%}"
            ),

            mo.md(
                f"**Recall**\n\n"
                f"## {ml_recall:.1%}"
            ),

            mo.md(
                f"**F1 Score**\n\n"
                f"## {ml_f1:.3f}"
            )

        ], widths="equal"),

        mo.md(f"""
    **Average Precision:** {ml_ap:.3f}

    **No-skill Average Precision:** {ml_y_test.mean():.3f}

    *Evaluated on unseen 2026 observations.*
    """)
    ])

    return (ml_auc,)


@app.cell
def _(alt, ml_auc, ml_probabilities, ml_y_test):

    from sklearn.metrics import roc_curve
    import pandas as _ml_pd

    # Calculate the ROC curve
    ml_fpr, ml_tpr, ml_thresholds = roc_curve(
        ml_y_test,
        ml_probabilities
    )

    ml_roc_data = _ml_pd.DataFrame({
        "false_positive_rate": ml_fpr,
        "true_positive_rate": ml_tpr
    })

    # Random prediction baseline
    ml_random_data = _ml_pd.DataFrame({
        "false_positive_rate": [0, 1],
        "true_positive_rate": [0, 1]
    })

    # Model performance curve
    ml_roc_chart = alt.Chart(ml_roc_data).mark_line(
        color="#2563EB",
        strokeWidth=3
    ).encode(
        x=alt.X(
            "false_positive_rate:Q",
            title="False Positive Rate"
        ),
        y=alt.Y(
            "true_positive_rate:Q",
            title="True Positive Rate"
        ),
        tooltip=[
            "false_positive_rate",
            "true_positive_rate"
        ]
    )

    # Random baseline
    ml_random_chart = alt.Chart(
        ml_random_data
    ).mark_line(
        color="gray",
        strokeDash=[5, 5]
    ).encode(
        x="false_positive_rate:Q",
        y="true_positive_rate:Q"
    )

    (ml_roc_chart + ml_random_chart).properties(
        title=f"Model Performance | ROC AUC: {ml_auc:.3f}",
        width="container",
        height=350
    ).interactive()

    return


@app.cell
def _(duckdb, ml_features, ml_model, ml_np, ml_periods, mo):

    # Select the latest available reporting period
    ml_latest_period = ml_periods["period_id"].max()

    ml_watchlist = ml_periods[
        (ml_periods["period_id"] == ml_latest_period)
        & (ml_periods["average_exposure"] > 0)
    ].copy()

    # Generate model scores
    ml_watchlist["risk_score"] = (
        ml_model.predict_proba(
            ml_np.log1p(ml_watchlist[ml_features])
        )[:, 1]
    )

    # Retrieve security information
    with duckdb.connect(
        "data/settleiq.duckdb",
        read_only=True
    ) as ml_watch_con:

        ml_security_names = ml_watch_con.execute("""
            SELECT security_id, symbol, description
            FROM securities
        """).df()

    # Combine predictions with security information
    ml_ranked_watchlist = ml_watchlist.merge(
        ml_security_names,
        on="security_id",
        how="left"
    )

    # Rank securities by model score
    ml_ranked_watchlist = ml_ranked_watchlist.sort_values(
        "risk_score",
        ascending=False
    ).reset_index(drop=True)

    mo.md(f"""
    ## Predictive Risk Watchlist

    **Securities evaluated:** {len(ml_ranked_watchlist)}

    Experimental ranking of securities based on their
    likelihood of experiencing doubled average reported
    FTD exposure in the next reporting period.

    *Model scores are not calibrated probabilities.*
    """)

    return (ml_ranked_watchlist,)


@app.cell
def _(mo):

    ml_watch_limit = mo.ui.slider(
        start=5,
        stop=50,
        step=5,
        value=10,
        label="Number of securities to investigate",
        show_value=True
    )

    ml_watch_limit

    return (ml_watch_limit,)


@app.cell
def _(ml_ranked_watchlist, ml_watch_limit, mo):

    ml_watch_display = ml_ranked_watchlist.head(
        ml_watch_limit.value
    ).copy()

    ml_watch_display["Model score (%)"] = (
        ml_watch_display["risk_score"] * 100
    ).round(1)

    ml_watch_display["Average exposure (USD)"] = (
        ml_watch_display["average_exposure"].round(2)
    )

    ml_watch_display["Peak exposure (USD)"] = (
        ml_watch_display["peak_exposure"].round(2)
    )

    ml_watch_display = ml_watch_display[
        [
            "symbol",
            "description",
            "security_id",
            "Model score (%)",
            "Average exposure (USD)",
            "Peak exposure (USD)",
            "reported_days"
        ]
    ]

    mo.ui.table(ml_watch_display)

    return


if __name__ == "__main__":
    app.run()
