from dotenv import load_dotenv
import marimo

__generated_with = "0.25.1"
app = marimo.App(width="full")


@app.cell(hide_code=True)
def _():
    import marimo as mo
    import duckdb
    import altair as alt
    import pandas as pd
    import numpy as np
    import os
    import requests
    from dotenv import load_dotenv
    from sklearn.linear_model import LogisticRegression
    from sklearn.preprocessing import StandardScaler
    from sklearn.pipeline import make_pipeline
    from sklearn.metrics import (
        accuracy_score, precision_score, recall_score, f1_score,
        roc_auc_score, average_precision_score, roc_curve
    )
    _ = load_dotenv()
    return mo, duckdb, alt, pd, np, os, requests, LogisticRegression, StandardScaler, make_pipeline, accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, average_precision_score, roc_curve



@app.cell(hide_code=True)
def _(mo):
    page = mo.ui.radio(
        options=[
            "Overview",
            "Market Risk",
            "AI Analyst",
            "Reconciliation",
            "Predictive"
        ],
        value="Overview",
        inline=True,
        label=""
    )

    mo.vstack(
        [
            mo.Html("""
            <style>
                @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

                html, body, main {
                    background: #EEF6FF !important;
                    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
                    color: #0F172A !important;
                }

                h1, h2, h3, h4, h5, h6, p, div, span, label {
                    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
                }

                h2 {
                    font-size: 34px !important;
                    font-weight: 800 !important;
                    letter-spacing: -0.02em;
                    color: #0F172A !important;
                }

                h3 {
                    font-size: 22px !important;
                    font-weight: 700 !important;
                    color: #0F172A !important;
                }

                .siq-header {
                    background: linear-gradient(135deg, #08203E 0%, #123A6B 55%, #1D4E89 100%);
                    color: white;
                    border-radius: 20px;
                    padding: 34px 36px;
                    box-shadow: 0 14px 34px rgba(15, 23, 42, 0.18);
                    border: 1px solid rgba(255,255,255,0.08);
                }

                .siq-kicker {
                    color: #93C5FD;
                    font-size: 12px;
                    letter-spacing: 2.6px;
                    font-weight: 800;
                    text-transform: uppercase;
                    margin-bottom: 10px;
                }

                .siq-logo {
                    font-size: 56px;
                    font-weight: 800;
                    line-height: 1;
                    margin-bottom: 14px;
                }

                .siq-subtitle {
                    color: #E2E8F0;
                    font-size: 21px;
                    font-weight: 500;
                    margin-bottom: 20px;
                }

                .siq-footer {
                    color: #BFDBFE;
                    font-size: 12px;
                    letter-spacing: 0.06em;
                    font-weight: 600;
                    text-transform: uppercase;
                }

                /* Make the radio navigation feel like professional buttons */
                label:has(input[type="radio"]) {
                    display: inline-flex !important;
                    align-items: center !important;
                    gap: 8px !important;
                    padding: 10px 16px !important;
                    border-radius: 999px !important;
                    border: 1px solid #D6E4F5 !important;
                    background: #FFFFFF !important;
                    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
                    transition: all 0.2s ease;
                    margin-right: 8px !important;
                    cursor: pointer !important;
                    font-weight: 600 !important;
                    color: #334155 !important;
                }

                label:has(input[type="radio"]:checked) {
                    background: linear-gradient(180deg, #2563EB, #1D4ED8) !important;
                    color: white !important;
                    border-color: #1D4ED8 !important;
                    box-shadow: 0 8px 20px rgba(37, 99, 235, 0.25);
                }

                input[type="radio"] {
                    accent-color: #2563EB !important;
                }

                .siq-section-card {
                    background: rgba(255,255,255,0.78);
                    border: 1px solid #DCEAF8;
                    border-radius: 18px;
                    padding: 20px 22px;
                    box-shadow: 0 8px 24px rgba(15, 23, 42, 0.05);
                    backdrop-filter: blur(6px);
                }
            </style>

            <div class="siq-header">
                <div class="siq-kicker">Securities Operations Intelligence</div>
                <div class="siq-logo">SettleIQ<span style="color:#38BDF8;">.</span></div>
                <div class="siq-subtitle">
                    Settlement intelligence. Operational risk. Digital securities.
                </div>
                <div class="siq-footer">
                    SEC historical data &nbsp; | &nbsp; digital asset simulation &nbsp; | &nbsp; independent prototype
                </div>
            </div>
            """),

            page.style({
                "background": "rgba(255,255,255,0.72)",
                "padding": "18px 20px",
                "border": "1px solid #DCEAF8",
                "border-radius": "18px",
                "box-shadow": "0 8px 22px rgba(15, 23, 42, 0.05)"
            })
        ],
        gap=1.2
    )

    return page,


@app.cell(hide_code=True)
def _(mo, pd):
    # Shared display helpers keep the presentation consistent.
    
    def metric_row(items):
        return mo.hstack(
        [
            mo.vstack(
                [
                    mo.md(
                        f"<div style='font-size:12px; font-weight:700; "
                        f"letter-spacing:0.06em; text-transform:uppercase; "
                        f"color:#64748B;'>{label}</div>"
                    ),
                    mo.md(
                        f"<div style='font-size:40px; font-weight:800; "
                        f"color:#0F172A; line-height:1.1;'>{value}</div>"
                    )
                ],
                gap=0.6
            ).style({
                "background": "linear-gradient(180deg, #FFFFFF 0%, #F8FBFF 100%)",
                "border": "1px solid #DCEAF8",
                "border-radius": "18px",
                "padding": "22px",
                "box-shadow": "0 8px 24px rgba(15, 23, 42, 0.05)",
                "border-top": "4px solid #3B82F6"
            })
            for label, value in items
        ],
        widths="equal",
        gap=1,
        wrap=True
    )



    def usd(value):
        if pd.isna(value):
            return "Unavailable"
        return f"USD {value:,.2f}"


    def units(value):
        if pd.isna(value):
            return "Record unavailable"
        return f"{value:,.0f}"
    return metric_row, usd, units


@app.cell(hide_code=True)
def _(duckdb):
    # Market overview: aggregate inside DuckDB, not in browser memory.
    with duckdb.connect("data/settleiq.duckdb", read_only=True) as _con:
        overview = _con.execute("""
            SELECT COUNT(*) AS total_records,
                   COUNT(DISTINCT security_id) AS total_securities,
                   MIN(settlement_date) AS first_date,
                   MAX(settlement_date) AS last_date
            FROM settlement_failures
        """).df()
        daily_trend = _con.execute("""
            SELECT CAST(settlement_date AS DATE) AS date,
                   COUNT(*) AS failure_records,
                   SUM(quantity_fails) AS failed_quantity,
                   SUM(estimated_exposure) AS daily_exposure
            FROM settlement_failures
            GROUP BY date ORDER BY date
        """).df()
        latest_market = _con.execute("""
            SELECT s.symbol, s.description, f.security_id,
                   SUM(f.estimated_exposure) AS exposure
            FROM settlement_failures f
            JOIN securities s ON f.security_id = s.security_id
            WHERE f.settlement_date = (SELECT MAX(settlement_date) FROM settlement_failures)
              AND f.estimated_exposure IS NOT NULL
            GROUP BY s.symbol, s.description, f.security_id
            ORDER BY exposure DESC LIMIT 10
        """).df()
    return overview, daily_trend, latest_market


@app.cell(hide_code=True)
def _(alt, daily_trend, latest_market, metric_row, mo, overview, usd):
    # Dashboard snapshot uses a single reporting date for exposure.
    _overview = overview.iloc[0]
    _latest = daily_trend.iloc[-1]
    _daily = daily_trend.assign(exposure_billions=daily_trend["daily_exposure"] / 1e9)
    _top = latest_market.assign(exposure_millions=latest_market["exposure"] / 1e6)

    
    # Historical market trend
    _market_line = alt.Chart(_daily).mark_line(
        color="#2563EB",
        strokeWidth=2
    ).encode(
        x=alt.X(
            "date:T",
            title="Settlement date",
            axis=alt.Axis(format="%b %Y")
        ),
        y=alt.Y(
            "exposure_billions:Q",
            title="Estimated FTD value (USD billions)"
        ),
        tooltip=[
            alt.Tooltip("date:T", title="Date", format="%Y-%m-%d"),
            alt.Tooltip("exposure_billions:Q", title="USD billions", format=",.2f"),
            alt.Tooltip("failure_records:Q", title="Records", format=",")
        ]
    )

    # Identify the June 29 settlement anomaly
    _peak_data = _daily[
        _daily["date"].dt.strftime("%Y-%m-%d") == "2026-06-29"
    ].copy()

    _peak_data["annotation"] = _peak_data[
        "exposure_billions"
    ].apply(lambda value: f"June 29, 2026 | USD {value:,.2f}B")

    # Highlight the exceptional observation
    _peak_point = alt.Chart(_peak_data).mark_circle(
        color="#DC2626",
        size=150,
        opacity=1
    ).encode(
        x="date:T",
        y="exposure_billions:Q",
        tooltip=[
            alt.Tooltip("date:T", format="%Y-%m-%d"),
            alt.Tooltip("exposure_billions:Q", format=",.2f"),
            alt.Tooltip("failure_records:Q", format=",")
        ]
    )

    # Add a permanent annotation
    _peak_label = alt.Chart(_peak_data).mark_text(
        align="right",
        baseline="top",
        dx=-14,
        dy=8,
        fontSize=13,
        fontWeight="bold",
        color="#B91C1C"
    ).encode(
        x="date:T",
        y="exposure_billions:Q",
        text="annotation:N"
    )

    _market_chart = (
        _market_line + _peak_point + _peak_label
    ).properties(
        width="container",
        height=350
    ).interactive()


    _top_chart = alt.Chart(_top).mark_bar(color="#0d9488", cornerRadiusEnd=3).encode(
        x=alt.X("exposure_millions:Q", title="Estimated FTD value (USD millions)"),
        y=alt.Y("symbol:N", sort="-x", title=None),
        tooltip=["symbol:N", "security_id:N", "description:N",
                 alt.Tooltip("exposure:Q", title="USD", format=",.2f")]
    ).properties(width="container", height=285)

    overview_panel = mo.vstack([
        mo.md("## Market Intelligence Overview"),
    mo.md("**Business question:** How can financial operations and risk analysts identify unusual securities settlement activity, investigate outstanding fails-to-deliver, and understand the estimated financial significance using real SEC data?"),
        mo.md(f"**Latest available SEC settlement date:** {_latest['date']:%B %d, %Y}  |  Historical data, not live market data."),
        metric_row([
            ("SEC observations", f"{_overview['total_records']:,.0f}"),
            ("Unique security IDs", f"{_overview['total_securities']:,.0f}"),
            ("Latest daily estimated FTD value", f"USD {_latest['daily_exposure']/1e9:,.2f}B"),
            ("Latest day records", f"{_latest['failure_records']:,.0f}")
        ]),
        mo.md("### Historical market trend"), _market_chart,

        mo.vstack([
            mo.md("**MARKET EVENT SPOTLIGHT · JUNE 29, 2026**"),

            mo.md(
                "SettleIQ identified an exceptional spike in "
                "estimated outstanding FTD value, reaching "
                "approximately USD 435.23 billion."
            ),

            mo.md(
                "The anomaly coincided with a documented "
                "DTCC settlement disruption. Reported daily "
                "FTD value declined to USD 16.41 billion "
                "the following day."
            ),

            mo.md(
                "**Interpretation:** The timing warrants "
                "further operational investigation, but does "
                "not establish the cause of every reported fail. "
                "Estimated FTD values do not represent actual losses."
            ),

            mo.md(
                "[Source: Bloomberg, June 30, 2026]"
                "(https://news.bloomberglaw.com/securities-law/"
                "erroneous-trades-force-dtcc-to-take-a-rare-double-settlement-day)"
            )

        ], gap=1).style({
            "background": "#EFF6FF",
            "border": "1px solid #BFDBFE",
            "border-left": "4px solid #2563EB",
            "border-radius": "12px",
            "padding": "20px"
        }),

        mo.md("### Largest reported exposures on the latest date"), _top_chart,
        mo.md(f"**Coverage:** {_overview['first_date']:%Y-%m-%d} to {_overview['last_date']:%Y-%m-%d}. "
              "Estimated value equals outstanding failed quantity multiplied by the SEC-reported reference price. "
              "Missing prices are excluded from value totals. Outstanding balances can persist across days; "
              "they are not realized losses, new fails, or failure rates. The dataset has no total settlement volume."),
        mo.md("[SEC Fails-to-Deliver data](https://www.sec.gov/data-research/sec-markets-data/fails-deliver-data) · "
              "Use Market Risk to screen and investigate, AI Analyst for grounded explanations, "
              "Reconciliation for simulated operational exceptions, and Predictive for experimental scores.")
    ], gap=2)
    return overview_panel,


@app.cell(hide_code=True)
def _(mo):
    ticker_search = mo.ui.text(value="AAPL", label="Security ticker", placeholder="AAPL, SPY, NVDA")
    scanner_minimum = mo.ui.slider(start=0, stop=100, step=5, value=5,
        label="Minimum latest exposure (USD millions)", show_value=True)
    return ticker_search, scanner_minimum


@app.cell(hide_code=True)
def _(duckdb, ticker_search):
    # REQUIRED SQL JOIN: parameterized search joins securities and failures.
    with duckdb.connect("data/settleiq.duckdb", read_only=True) as _con:
        security_history = _con.execute("""
            SELECT CAST(f.settlement_date AS DATE) AS date, s.symbol,
                   SUM(f.quantity_fails) AS failed_quantity,
                   SUM(f.estimated_exposure) AS exposure
            FROM settlement_failures f
            JOIN securities s ON f.security_id = s.security_id
            WHERE s.symbol = ? AND f.estimated_exposure IS NOT NULL
            GROUP BY date, s.symbol ORDER BY date
        """, [ticker_search.value.strip().upper()]).df()
    risk_history = security_history.sort_values("date").copy()
    return risk_history,


@app.cell(hide_code=True)
def _(alt, metric_row, mo, risk_history, usd):
    if risk_history.empty:
        risk_panel = mo.md("No priced SEC observations found for this ticker.")
    else:
        _latest = risk_history.iloc[-1]
        _prior = risk_history.iloc[:-1].tail(20)
        _median = _prior["exposure"].median()
        _valid = len(_prior) >= 5 and _median > 0
        _multiple = _latest["exposure"] / _median if _valid else None
        _priority = ("High priority" if _multiple >= 2 else "Elevated" if _multiple >= 1.25 else "Normal range") if _valid else "Insufficient history"
        _chart_data = risk_history.assign(exposure_millions=risk_history["exposure"] / 1e6)
        _chart = alt.Chart(_chart_data).mark_line(color="#2563eb", point=True).encode(
            x=alt.X("date:T", title="Settlement date"),
            y=alt.Y("exposure_millions:Q", title="Estimated FTD value (USD millions)"),
            tooltip=[alt.Tooltip("date:T", format="%Y-%m-%d"), "symbol:N",
                     alt.Tooltip("failed_quantity:Q", format=","),
                     alt.Tooltip("exposure:Q", title="USD", format=",.2f")]
        ).properties(width="container", height=300).interactive()
        risk_panel = mo.vstack([
            mo.md(f"### {_latest['symbol']} · {_priority}"),
            mo.md(f"Latest priced observation: **{_latest['date']:%Y-%m-%d}**"),
            metric_row([
                ("Latest estimated FTD value", usd(_latest["exposure"])),
                ("Prior median", usd(_median) if _valid else "N/A"),
                ("Exposure multiple", f"{_multiple:.2f}x" if _valid else "N/A"),
                ("Change from median", f"{(_multiple-1)*100:+.1f}%" if _valid else "N/A")
            ]),
            _chart,
            mo.md("Baseline: up to 20 previous priced reporting days (minimum five). "
                  "Screening cutoffs: 1.25x elevated, 2x high. These are experimental rules, not regulatory standards. "
                  "Tickers can combine multiple security IDs; unreported days are not assumed to be zero."),
            mo.accordion({"View daily records": mo.ui.table(risk_history)})
        ], gap=2)
    return risk_panel,


@app.cell(hide_code=True)
def _(duckdb, scanner_minimum):
    # Original market scanner: individual CUSIPs, 90-day lookback.
    with duckdb.connect("data/settleiq.duckdb", read_only=True) as _con:
        scanner_results = _con.execute("""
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
    return scanner_results,


@app.cell(hide_code=True)
def _(alt, mo, scanner_results):
    if scanner_results.empty:
        scanner_panel = mo.md("No securities meet this threshold. Try lowering the minimum exposure.")
    else:
        _data = scanner_results.assign(exposure_millions=scanner_results["latest_exposure"] / 1e6)
        _chart = alt.Chart(_data.head(10)).mark_bar(cornerRadiusEnd=3).encode(
            x=alt.X("exposure_millions:Q", title="Latest estimated value (USD millions)"),
            y=alt.Y("symbol:N", sort="-x", title=None),
            color=alt.Color("priority:N", scale=alt.Scale(domain=["High", "Elevated"], range=["#dc2626", "#d97706"])),
            tooltip=["symbol:N", "security_id:N", "priority:N",
                     alt.Tooltip("latest_exposure:Q", format=",.2f"),
                     alt.Tooltip("exposure_multiple:Q", format=".2f")]
        ).properties(width="container", height=270)
        _table = scanner_results.rename(columns={
            "symbol":"Ticker", "description":"Security", "security_id":"CUSIP",
            "latest_reported_date":"Date", "latest_exposure":"Latest value (USD)",
            "historical_median":"Prior median (USD)", "exposure_multiple":"Multiple",
            "historical_days":"Prior days", "priority":"Priority"})
        scanner_panel = mo.vstack([_chart, mo.ui.table(_table)], gap=2)
    return scanner_panel,


@app.cell(hide_code=True)
def _(duckdb, mo, risk_history, ticker_search, usd):
    # REQUIRED VERIFICATION: recalculate exposure independently from raw fields.
    # No stray X and no mo.stop: missing data must not stop other pages.
    if risk_history.empty:
        verification_panel = mo.md("Select a ticker with priced data to run verification.")
    else:
        _date = risk_history.iloc[-1]["date"].date()
        _sql_value = risk_history.iloc[-1]["exposure"]
        with duckdb.connect("data/settleiq.duckdb", read_only=True) as _con:
            _ids = _con.execute("SELECT security_id FROM securities WHERE symbol = ?",
                [ticker_search.value.strip().upper()]).fetchall()
            _rows = _con.execute("""
                SELECT security_id, quantity_fails, price FROM settlement_failures
                WHERE CAST(settlement_date AS DATE) = ?
            """, [_date]).fetchall()
        _security_ids = {row[0] for row in _ids}
        _python_value = 0.0
        for _security, _quantity, _price in _rows:
            if _security in _security_ids and _price is not None and _quantity is not None:
                _python_value += _quantity * _price
        _difference = abs(_python_value - _sql_value)
        _passed = _difference < 0.01
        verification_panel = mo.md(f"""
        **{'PASS' if _passed else 'FAIL'} — independent Python vs. SQL**

        Date: {_date}  
        SQL result: {usd(_sql_value)}  
        Python (quantity × price): {usd(_python_value)}  
        Absolute difference: {usd(_difference)}
        """).callout(kind="success" if _passed else "danger")
    return verification_panel,


@app.cell(hide_code=True)
def _(mo):
    
    ai_form = mo.md("""
    **Analysis scope**

    The AI Analyst investigates one security at a time
    using historical SEC settlement data. For cross-security
    risk rankings, visit the Market Risk section.

    **Ticker**

    {ticker}

    **Investigation question**

    {question}
    """).batch(
        ticker=mo.ui.text(value="AAPL"),
        question=mo.ui.text_area(
            value="Why should this security be investigated?",
            full_width=True
        )
    ).form(
        submit_button_label="Generate Intelligence Report"
    )

    return ai_form,


@app.cell(hide_code=True)
def _(ai_form, duckdb, mo, os, requests, usd):
    # REQUIRED AI STEP: the authorized course model interprets SQL-derived facts.
    # A helper returns a status panel instead of stopping downstream dashboard cells.
    def _generate_report(submission):
        if submission is None:
            return mo.md("Submit a ticker and question to generate a report.")
        ticker = submission["ticker"].strip().upper()
        question = submission["question"].strip()
        if not ticker or not question:
            return mo.md("Enter a ticker and a question.")
        if len(question) > 1500:
            return mo.md("Please keep your question under 1,500 characters.")
        with duckdb.connect("data/settleiq.duckdb", read_only=True) as con:
            data = con.execute("""
                SELECT CAST(f.settlement_date AS DATE) AS date,
                       SUM(f.quantity_fails) AS failed_quantity,
                       SUM(f.estimated_exposure) AS exposure
                FROM settlement_failures f
                JOIN securities s ON f.security_id = s.security_id
                WHERE s.symbol = ? AND f.estimated_exposure IS NOT NULL
                GROUP BY date ORDER BY date DESC LIMIT 21
            """, [ticker]).df()
        if data.empty:
            return mo.md("No priced SEC records found for this ticker.")
        latest = data.iloc[0]["exposure"]
        baseline = data.iloc[1:]["exposure"].median()
        multiple = f"{latest/baseline:.2f}x" if len(data) >= 6 and baseline > 0 else "Insufficient history"
        context = f"""
        Ticker: {ticker}
        Latest priced date: {data.iloc[0]['date']}
        Latest estimated exposure: {usd(latest)}
        Prior median: {usd(baseline)}
        Exposure multiple: {multiple}
        Recent SEC observations (priced rows only):
        {data.to_string(index=False)}
        Analyst question: {question}
        """
        key = os.getenv("OPENROUTER_API_KEY")
        if not key:
            return mo.md("OpenRouter API key is not configured on the server.")
        try:
            response = requests.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                json={"model": "deepseek/deepseek-v4.1-flash-1017",
                      "messages": [
                          {"role": "system", "content": "You are a securities settlement operations analyst. "
                           "Use only supplied SEC data. Structure the report into Executive Summary, Key Risk Indicators, "
                           "Recommended Investigation and Data Limitations. Use USD instead of dollar signs. "
                           "Do not invent causes or figures; distinguish outstanding FTD values from actual losses. "
                           "Do not provide investment recommendations. If the question cannot be answered, say so."},
                          {"role": "user", "content": context}],
                      "temperature": 0.2, "reasoning": {"effort": "low"}, "max_tokens": 3000},
                timeout=120
            )
            response.raise_for_status()
            result = response.json()["choices"][0]
            report = result["message"]["content"]
            if not report:
                return mo.md(f"No report returned (finish reason: {result.get('finish_reason')}). Please retry.")
            return mo.vstack([
                mo.md(f"**Database evidence:** {usd(latest)} latest value | {usd(baseline)} prior median | {multiple}"),
                mo.md(report.replace("$", "USD ")),
                mo.md("AI interpretation can be incorrect. Verify figures against the underlying SEC records.")
            ], gap=2)
        except requests.HTTPError as error:
            return mo.md(f"AI service returned HTTP {error.response.status_code}. Please retry or check course model access.")
        except (requests.RequestException, KeyError, IndexError, ValueError, TypeError):
            return mo.md("Unable to generate the report. Please retry.")

    ai_panel = _generate_report(ai_form.value)
    return ai_panel,


@app.cell(hide_code=True)
def _(duckdb):
    # GOING FURTHER: FULL OUTER JOIN retains records missing from either system.
    with duckdb.connect("data/settleiq.duckdb", read_only=True) as _con:
        reconciliation_results = _con.execute("""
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
    return reconciliation_results,


@app.cell(hide_code=True)
def _(mo, reconciliation_results):
    recon_filter = mo.ui.dropdown(options=["Exceptions only", "All transactions", "Matched",
        "Missing digital record", "Unexpected digital record", "Ownership mismatch", "Quantity mismatch"],
        value="Exceptions only", label="Exception type")
    _recon_ids = reconciliation_results.loc[reconciliation_results["status"] != "Matched", "transaction_id"].tolist()
    recon_selector = mo.ui.dropdown(options=_recon_ids, value=_recon_ids[0] if _recon_ids else None,
        label="Transaction to investigate")
    return recon_filter, recon_selector


@app.cell(hide_code=True)
def _(alt, metric_row, mo, reconciliation_results, usd):
    _expected = reconciliation_results["expected_quantity"].notna().sum()
    _matched = (reconciliation_results["status"] == "Matched").sum()
    _exceptions = len(reconciliation_results) - _matched
    _rate = _matched / _expected if _expected else 0
    _total_value = reconciliation_results["estimated_exception_value"].sum()
    _counts = reconciliation_results["status"].value_counts().rename_axis("status").reset_index(name="count")
    _expected_counts = {"Matched":75, "Missing digital record":10, "Ownership mismatch":8,
        "Quantity mismatch":7, "Unexpected digital record":3}
    _recon_pass = dict(zip(_counts["status"], _counts["count"])) == _expected_counts
    _chart = alt.Chart(_counts[_counts["status"] != "Matched"]).mark_bar(color="#d97706", cornerRadiusEnd=3).encode(
        x=alt.X("count:Q", title="Transactions", axis=alt.Axis(tickMinStep=1)),
        y=alt.Y("status:N", title=None, sort="-x"), tooltip=["status:N", "count:Q"]
    ).properties(width="container", height=190)
    recon_summary = mo.vstack([
        mo.md("## Digital Asset Reconciliation Lab"),
        mo.md("**SIMULATED DATA ONLY.** Fictional assets and institutions"),
        metric_row([("Expected transfers", f"{_expected:,}"), ("Matched expected transfers", f"{_rate:.1%}"),
                    ("Operational exceptions", f"{_exceptions:,}"), ("Affected notional value", usd(_total_value))]),
        mo.md("### Exception distribution"), _chart,
        mo.md(f"**Simulation validation:** {'PASS' if _recon_pass else 'FAIL'} · Expected counts compared with actual SQL output. "
              "The match rate uses expected transfers; exceptions also include unexpected digital records.")
    ], gap=2)
    return recon_summary,


@app.cell(hide_code=True)
def _(mo, recon_filter, reconciliation_results):
    if recon_filter.value == "All transactions":
        _filtered = reconciliation_results.copy()
    elif recon_filter.value == "Exceptions only":
        _filtered = reconciliation_results[reconciliation_results["status"] != "Matched"].copy()
    else:
        _filtered = reconciliation_results[reconciliation_results["status"] == recon_filter.value].copy()

    # Improve missing-data labels based on user feedback
    _display = _filtered.copy()

    for _column in [
        "expected_owner",
        "recorded_owner",
        "expected_quantity",
        "recorded_quantity"
    ]:
        _display[_column] = (
            _display[_column]
            .astype("string")
            .fillna("No record")
        )

    recon_table_panel = mo.vstack([
        mo.md(f"**{len(_filtered)} transactions**"),
        mo.ui.table(_display)
    ])
    return recon_table_panel,


@app.cell(hide_code=True)
def _(mo, pd, recon_selector, reconciliation_results, units, usd):
    _selected = reconciliation_results[reconciliation_results["transaction_id"] == recon_selector.value]
    if _selected.empty:
        recon_case_panel = mo.md("No exception selected.")
    else:
        _case = _selected.iloc[0]
        _actions = {
            "Missing digital record": "Confirm whether the expected transfer was submitted and check processing status.",
            "Unexpected digital record": "Verify authorization and origin against the traditional register.",
            "Ownership mismatch": "Compare the recipient with authorized transfer instructions before approving reconciliation.",
            "Quantity mismatch": "Compare quantities across systems and investigate the outstanding difference."
        }
        _expected_owner = "Record unavailable" if pd.isna(_case['expected_owner']) else _case['expected_owner']
        _recorded_owner = "Record unavailable" if pd.isna(_case['recorded_owner']) else _case['recorded_owner']
        recon_case_panel = mo.vstack([
            mo.md(f"### {_case['transaction_id']} · {_case['asset']} · {_case['status']}"),
            mo.hstack([
                mo.vstack([mo.md("**Traditional register**"), mo.stat(value=str(_expected_owner), label="Expected recipient", bordered=True),
                    mo.stat(value=units(_case['expected_quantity']), label="Expected units", bordered=True)]),
                mo.vstack([mo.md("**Digital ledger**"), mo.stat(value=str(_recorded_owner), label="Recorded recipient", bordered=True),
                    mo.stat(value=units(_case['recorded_quantity']), label="Recorded units", bordered=True)])
            ], widths="equal"),
            mo.stat(value=usd(_case['estimated_exception_value']), label="Estimated affected notional value", bordered=True),
            mo.md("**Suggested investigation:** " + _actions.get(_case['status'], "Review both records.")),
            mo.md("Rule-based suggestions, not actual institutional procedures. Affected value is not a loss. "
                  "The prototype assumes unique transaction IDs, consistent asset IDs and one exception type per transaction.")
        ], gap=2)
    return recon_case_panel,


@app.cell(hide_code=True)
def _(duckdb):
    # Experimental ML dataset: original 200-security selection and aggregation.
    with duckdb.connect("data/settleiq.duckdb", read_only=True) as _con:
        ml_periods = _con.execute("""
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
    return ml_periods,


@app.cell(hide_code=True)
def _(ml_periods):
    # Copy the data instead of modifying the upstream DataFrame in place.
    _labeled = ml_periods.sort_values(["security_id", "period_id"]).copy()
    _labeled["next_exposure"] = _labeled.groupby("security_id")["average_exposure"].shift(-1)
    _labeled["next_period"] = _labeled.groupby("security_id")["period_id"].shift(-1)
    ml_dataset = _labeled[(_labeled["next_period"] == _labeled["period_id"] + 1) &
                          (_labeled["average_exposure"] > 0)].copy()
    ml_dataset["high_future_exposure"] = (ml_dataset["next_exposure"] >= 2 * ml_dataset["average_exposure"]).astype(int)
    ml_features = ["average_exposure", "peak_exposure", "average_failed_quantity", "reported_days"]
    _cutoff = 2026 * 24
    ml_train = ml_dataset[ml_dataset["next_period"] < _cutoff].copy()
    ml_test = ml_dataset[ml_dataset["period_id"] >= _cutoff].copy()
    return ml_dataset, ml_features, ml_train, ml_test


@app.cell(hide_code=True)
def _(LogisticRegression, StandardScaler, make_pipeline, ml_features, ml_test, ml_train, np):
    # Chronological holdout. Preprocessing is fitted only on training rows.
    ml_model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, random_state=42))
    ml_model.fit(np.log1p(ml_train[ml_features]), ml_train["high_future_exposure"])
    ml_predictions = ml_model.predict(np.log1p(ml_test[ml_features]))
    ml_probabilities = ml_model.predict_proba(np.log1p(ml_test[ml_features]))[:, 1]
    return ml_model, ml_predictions, ml_probabilities


@app.cell(hide_code=True)
def _(accuracy_score, alt, average_precision_score, f1_score, metric_row, ml_dataset, ml_predictions, ml_probabilities, ml_test, ml_train, mo, pd, precision_score, recall_score, roc_auc_score, roc_curve):
    _y = ml_test["high_future_exposure"]
    _accuracy = accuracy_score(_y, ml_predictions)
    _precision = precision_score(_y, ml_predictions, zero_division=0)
    _recall = recall_score(_y, ml_predictions, zero_division=0)
    _f1 = f1_score(_y, ml_predictions, zero_division=0)
    _auc = roc_auc_score(_y, ml_probabilities)
    _ap = average_precision_score(_y, ml_probabilities)
    _baseline = (_y == ml_train["high_future_exposure"].mode().iloc[0]).mean()
    _fpr, _tpr, _thresholds = roc_curve(_y, ml_probabilities)
    _curve = pd.DataFrame({"fpr":_fpr, "tpr":_tpr})
    _random = pd.DataFrame({"fpr":[0,1], "tpr":[0,1]})
    _roc = (alt.Chart(_curve).mark_line(color="#2563eb", strokeWidth=3).encode(
        x=alt.X("fpr:Q", title="False positive rate", scale=alt.Scale(domain=[0,1])),
        y=alt.Y("tpr:Q", title="True positive rate", scale=alt.Scale(domain=[0,1]))) +
        alt.Chart(_random).mark_line(color="#94a3b8", strokeDash=[5,5]).encode(x="fpr:Q", y="tpr:Q")
    ).properties(width="container", height=260, title=f"ROC curve · AUC {_auc:.3f}")
    ml_evaluation_panel = mo.vstack([
        metric_row([("Test accuracy", f"{_accuracy:.1%}"), ("Majority baseline", f"{_baseline:.1%}"),
                    ("ROC AUC", f"{_auc:.3f}"), ("Average precision", f"{_ap:.3f}")]),
        metric_row([("Precision", f"{_precision:.1%}"), ("Recall", f"{_recall:.1%}"),
                    ("F1", f"{_f1:.3f}"), ("No-skill average precision", f"{_y.mean():.3f}")]),
        _roc,
        mo.md(f"**Evaluation:** {len(ml_dataset):,} labeled security-period observations, "
              f"{len(ml_train):,} training rows (2025), {len(ml_test):,} test rows (2026). "
              "The target is a doubling of average priced daily outstanding FTD value in the next consecutive half-month. "
              "Model evaluation is conditional on priced observations in both periods. "
              "Low recall and modest discrimination limit use to experimental ranking, not automated decisions or live forecasts.")
    ], gap=2)
    return ml_evaluation_panel,


@app.cell(hide_code=True)
def _(duckdb, ml_features, ml_model, ml_periods, np):
    _latest_period = ml_periods["period_id"].max()
    _watch = ml_periods[(ml_periods["period_id"] == _latest_period) & (ml_periods["average_exposure"] > 0)].copy()
    _watch["risk_score"] = ml_model.predict_proba(np.log1p(_watch[ml_features]))[:, 1]
    with duckdb.connect("data/settleiq.duckdb", read_only=True) as _con:
        _names = _con.execute("SELECT security_id, symbol, description FROM securities").df()
    ml_ranked_watchlist = _watch.merge(_names, on="security_id", how="left").sort_values("risk_score", ascending=False)
    return ml_ranked_watchlist,


@app.cell(hide_code=True)
def _(mo):
    ml_watch_limit = mo.ui.slider(start=5, stop=50, step=5, value=10,
        label="Maximum results", show_value=True)
    ml_materiality = mo.ui.dropdown(options={"Any positive value":0, "USD 10,000":10000,
        "USD 100,000":100000, "USD 1 million":1000000, "USD 10 million":10000000},
        value="USD 100,000", label="Minimum average exposure")
    return ml_watch_limit, ml_materiality


@app.cell(hide_code=True)
def _(alt, ml_materiality, ml_ranked_watchlist, ml_watch_limit, mo):
    # Filter on economic significance before ranking, not after taking the top N.
    _eligible = ml_ranked_watchlist[ml_ranked_watchlist["average_exposure"] >= ml_materiality.value]
    _display = _eligible.head(ml_watch_limit.value).copy()
    _display["Model score (%)"] = (_display["risk_score"] * 100).round(1)
    _display["Average value (USD)"] = _display["average_exposure"].round(2)
    _display["Peak value (USD)"] = _display["peak_exposure"].round(2)
    if _display.empty:
        ml_watch_panel = mo.md("No securities match the materiality threshold. Try a lower value.")
    else:
        _chart = alt.Chart(_display.head(10)).mark_bar(color="#2563eb", cornerRadiusEnd=3).encode(
            x=alt.X("Model score (%):Q", title="Experimental model score (%)", scale=alt.Scale(domain=[0,100])),
            y=alt.Y("symbol:N", sort="-x", title=None),
            tooltip=["symbol:N", "security_id:N", "Model score (%):Q", "Average value (USD):Q"]
        ).properties(width="container", height=250)
        ml_watch_panel = mo.vstack([
            mo.md(f"**{len(_display)} shown · {len(_eligible)} eligible · {len(ml_ranked_watchlist)} scored**"),
            _chart,
            mo.ui.table(_display[["symbol", "security_id", "description", "Model score (%)",
                                "Average value (USD)", "Peak value (USD)", "reported_days"]])
        ], gap=2)
    return ml_watch_panel,


@app.cell(hide_code=True)
def _(ai_form, ai_panel, daily_trend, ml_evaluation_panel, ml_materiality, ml_watch_limit, ml_watch_panel, mo, overview_panel, page, recon_case_panel, recon_filter, recon_selector, recon_summary, recon_table_panel, risk_panel, scanner_minimum, scanner_panel, ticker_search, verification_panel):
    # Only the selected section is rendered. The navigation widget itself is separate,
    # so changing a ticker or slider does not recreate the navigation control.
    if page.value == "Overview":
        _section = overview_panel
    elif page.value == "Market Risk":
        _section = mo.vstack([
            mo.md("## Market Risk Scanner"),
            mo.md(f"**As of {daily_trend.iloc[-1]['date']:%Y-%m-%d}.** Top 20 individual security IDs by latest estimated FTD value "
                  "among those at least 1.25x their median over up to 20 previous priced days in a 90-day window (minimum five)."),
            scanner_minimum, scanner_panel,
            mo.md("## Security Risk Explorer"), ticker_search, risk_panel,
            mo.accordion({"Data integrity · independent Python vs. SQL check":verification_panel})
        ], gap=2)

    elif page.value == "AI Analyst":
        _section = mo.vstack([

            mo.md("## AI Risk Analyst"),

            mo.md(
                "Generate an intelligence report grounded "
                "in historical SEC settlement data."
            ),

            mo.md(
                "**DeepSeek via OpenRouter** | "
                "Latest 21 priced observations | "
                "Do not enter confidential information."
            ),

            ai_form.style({
                "background": "#FFFFFF",
                "padding": "20px",
                "border": "1px solid #E2E8F0",
                "border-radius": "12px"
            }),

            mo.vstack([

                mo.Html("""
                <div style="
                    color:#2563EB;
                    font-size:11px;
                    font-weight:700;
                    letter-spacing:2px;
                ">
                    SETTLEIQ INTELLIGENCE REPORT
                </div>
                """),

                ai_panel

            ], gap=2).style({
                "background": "#FFFFFF",
                "padding": "28px",
                "border": "1px solid #E2E8F0",
                "border-radius": "12px",
                "box-shadow": "0 2px 8px rgba(15,23,42,0.05)"
            })

        ], gap=2)

    elif page.value == "Reconciliation":
        _section = mo.vstack([recon_summary, mo.md("### Operational exception queue"), recon_filter, recon_table_panel,
            mo.md("### Exception investigator"), recon_selector, recon_case_panel], gap=2)
    else:
        _section = mo.vstack([mo.md("## Predictive Risk Intelligence"),
            mo.md(f"**Historical snapshot through {daily_trend.iloc[-1]['date']:%Y-%m-%d}.** "
                  "Rankings use the latest available half-month of priced data, which may be incomplete. "
                  "Model scores are conditional, uncalibrated and not probabilities of individual settlement failures."),
            mo.hstack([ml_materiality, ml_watch_limit], widths="equal", wrap=True), ml_watch_panel,
            mo.accordion({"Model evaluation and methodology":ml_evaluation_panel})], gap=2)

    mo.vstack([
        _section.style({
            "background": "#F5F9FF",
            "padding": "28px",
            "border": "1px solid #DCEAF8",
            "border-radius": "20px",
            "box-shadow": "0 10px 28px rgba(15,23,42,0.05)"
        }),

        mo.md(
            "SettleIQ · OIM6301 · Independent educational prototype"
            " · Historical SEC data and clearly labeled simulation"
        ).style({
            "color": "#64748B",
            "font-size": "12px",
            "text-align": "center",
            "padding": "15px"
        })

    ], gap=1)
    return


if __name__ == "__main__":
    app.run()
