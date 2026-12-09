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
