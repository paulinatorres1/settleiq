
import os
import pandas as pd
import duckdb
import requests


# 1. Download SEC data

url = "https://www.sec.gov/files/data/fails-deliver-data/cnsfails202611a.zip"

headers = {
    "User-Agent": "SettleIQ student project ptorresmartinez1@babson.edu"
}

response = requests.get(url, headers=headers)
response.raise_for_status()

os.makedirs("data", exist_ok=True)

with open("data/sec_fails.zip", "wb") as file:
    file.write(response.content)


# 2. Read the SEC data

df = pd.read_csv(
    "data/sec_fails.zip",
    sep="|",
    compression="zip",
    dtype=str
)

df.columns = df.columns.str.strip()


# 3. Rename the columns

df = df.rename(columns={
    "SETTLEMENT DATE": "settlement_date",
    "CUSIP": "cusip",
    "SYMBOL": "symbol",
    "QUANTITY (FAILS)": "quantity_fails",
    "DESCRIPTION": "description",
    "PRICE": "price"
})


# 4. Clean the data

df["settlement_date"] = pd.to_datetime(
    df["settlement_date"],
    format="%Y%m%d",
    errors="coerce"
)

df["cusip"] = df["cusip"].str.strip()
df["symbol"] = df["symbol"].str.strip()
df["description"] = df["description"].str.strip()

df["quantity_fails"] = pd.to_numeric(
    df["quantity_fails"],
    errors="coerce"
)

df["price"] = pd.to_numeric(
    df["price"],
    errors="coerce"
)

df = df.dropna(
    subset=["settlement_date", "cusip", "quantity_fails"]
)

df = df[df["cusip"] != ""]


# 5. Calculate estimated financial exposure

df["security_id"] = df["cusip"]

df["estimated_exposure"] = (
    df["quantity_fails"] * df["price"]
)


# 6. Create the securities table

securities = df[
    ["security_id", "cusip", "symbol", "description"]
].drop_duplicates(subset=["security_id"])


# 7. Create the settlement failures table

settlement_failures = df[
    [
        "settlement_date",
        "security_id",
        "quantity_fails",
        "price",
        "estimated_exposure"
    ]
]


# 8. Create the DuckDB database

with duckdb.connect("data/settleiq.duckdb") as con:

    con.register("securities_df", securities)
    con.register("failures_df", settlement_failures)

    con.execute("""
        CREATE OR REPLACE TABLE securities AS
        SELECT * FROM securities_df
    """)

    con.execute("""
        CREATE OR REPLACE TABLE settlement_failures AS
        SELECT * FROM failures_df
    """)

    # Join both tables

    con.execute("""
        CREATE OR REPLACE VIEW settlement_failures_detail AS
        SELECT
            f.settlement_date,
            s.security_id,
            s.cusip,
            s.symbol,
            s.description,
            f.quantity_fails,
            f.price,
            f.estimated_exposure
        FROM settlement_failures f
        JOIN securities s
        ON f.security_id = s.security_id
    """)

    records = con.execute(
        "SELECT COUNT(*) FROM settlement_failures"
    ).fetchone()[0]

    companies = con.execute(
        "SELECT COUNT(*) FROM securities"
    ).fetchone()[0]


# 9. Display results

print("SettleIQ database created successfully!")
print("Total records:", records)
print("Total securities:", companies)
print("Database: data/settleiq.duckdb")
