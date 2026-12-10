import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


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


if __name__ == "__main__":
    app.run()
