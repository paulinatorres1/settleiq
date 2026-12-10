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


if __name__ == "__main__":
    app.run()


@app.cell
def _(mo):
    import duckdb

    # Connect to our database
    con = duckdb.connect(
        "data/settleiq.duckdb",
        read_only=True
    )

    # Calculate basic statistics
    summary = con.execute("""
        SELECT
            COUNT(*) AS total_records,
            COUNT(DISTINCT security_id) AS total_securities,
            SUM(estimated_exposure) AS total_exposure,
            MAX(settlement_date) AS latest_date
        FROM settlement_failures_detail
    """).df()

    con.close()

    mo.md("## SEC Data Overview")
    mo.ui.table(summary)
    return

