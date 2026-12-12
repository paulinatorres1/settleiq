
import os
import pandas as pd
import duckdb
import requests
import time



# 1. Download historical SEC data

headers = {
    "User-Agent": "SettleIQ Student Project ptorresmartinez1@babson.edu",
    "Accept-Encoding": "gzip, deflate"
}

download_folder = "db/data/sec_downloads"
os.makedirs("data", exist_ok=True)

files_to_download = []

# Download 2025 and available 2026 files

for year in [2025, 2026]:
    for month in range(1, 13):

        if year == 2026 and month > 11:
            continue

        for half in ["a", "b"]:

            # November 2026 second half is not available yet
            if year == 2026 and month == 11 and half == "b":
                continue

            filename = f"cnsfails{year}{month:02d}{half}.zip"

            # SEC uses a different folder for May 2026
            if year == 2026 and month == 5:
                base_url = "https://www.sec.gov/files/data/other/fails-deliver-data/"
            else:
                base_url = "https://www.sec.gov/files/data/fails-deliver-data/"

            file_path = os.path.join(download_folder, filename)

            # Reuse files already downloaded
            if os.path.exists(file_path):
                files_to_download.append(file_path)
                continue

            url = base_url + filename

            response = requests.get(
                url,
                headers=headers,
                timeout=60
            )

            if response.status_code == 404:
                print("Not available:", filename)
                continue

            response.raise_for_status()

            with open(file_path, "wb") as file:
                file.write(response.content)

            files_to_download.append(file_path)

            print("Downloaded:", filename)

            time.sleep(0.2)


# 2. Read and combine SEC data

data_frames = []

for file_path in files_to_download:

    period_df = pd.read_csv(
        file_path,
        sep="|",
        compression="zip",
        dtype=str
    )

    period_df.columns = period_df.columns.str.strip()

    data_frames.append(period_df)


if not data_frames:
    raise ValueError("No SEC data files were downloaded.")

df = pd.concat(data_frames, ignore_index=True)

df.columns = df.columns.str.strip()

print("Total SEC files loaded:", len(data_frames))
print("Total raw records:", len(df))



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

    total_securities = con.execute(
    "SELECT COUNT(*) FROM securities"
).fetchone()[0]

first_date = df["settlement_date"].min().date()
last_date = df["settlement_date"].max().date()


# 9. Display results

print("SettleIQ database created successfully!")
print("Total records:", records)
print("Total securities:", total_securities)
print("Date range:", first_date, "to", last_date)
print("Database: data/settleiq.duckdb")


# 10. Simulate digital securities transactions

import random

rng = random.Random(42)

# Fictional securities and reference prices
digital_assets = {
    "ADR-A": 125.00,
    "ADR-B": 85.00,
    "ADR-C": 210.00,
    "ADR-D": 65.00
}

# Fictional financial institution accounts
accounts = [
    "Institution A",
    "Institution B",
    "Institution C",
    "Institution D",
    "Institution E"
]

traditional_records = []
digital_records = []

# Select transactions that will contain exceptions
exception_ids = rng.sample(range(1, 101), 25)

missing_ids = exception_ids[:10]
ownership_ids = exception_ids[10:18]
quantity_ids = exception_ids[18:25]

# Generate 100 expected securities transfers
for i in range(1, 101):

    transaction_id = f"TX-{i:03d}"

    asset = rng.choice(list(digital_assets.keys()))
    owner = rng.choice(accounts)
    quantity = rng.randint(100, 5000)

    traditional_records.append({
        "transaction_id": transaction_id,
        "asset": asset,
        "expected_owner": owner,
        "expected_quantity": quantity,
        "reference_price": digital_assets[asset]
    })

    # Simulate missing digital transactions
    if i in missing_ids:
        continue

    recorded_owner = owner
    recorded_quantity = quantity

    # Simulate ownership discrepancies
    if i in ownership_ids:

        other_accounts = [
            account for account in accounts
            if account != owner
        ]

        recorded_owner = rng.choice(other_accounts)

    # Simulate quantity discrepancies
    if i in quantity_ids:
        recorded_quantity = quantity - rng.randint(1, 50)

    digital_records.append({
        "transaction_id": transaction_id,
        "asset": asset,
        "recorded_owner": recorded_owner,
        "recorded_quantity": recorded_quantity
    })


# Generate three unexpected digital records
for i in range(101, 104):

    digital_records.append({
        "transaction_id": f"TX-{i:03d}",
        "asset": rng.choice(list(digital_assets.keys())),
        "recorded_owner": rng.choice(accounts),
        "recorded_quantity": rng.randint(100, 5000)
    })


# Convert simulated records into DataFrames
traditional_df = pd.DataFrame(traditional_records)
digital_df = pd.DataFrame(digital_records)


# 11. Save simulated records in DuckDB

with duckdb.connect("data/settleiq.duckdb") as con:

    con.register("traditional_df", traditional_df)
    con.register("digital_df", digital_df)

    con.execute("""
        CREATE OR REPLACE TABLE simulated_traditional_register AS
        SELECT * FROM traditional_df
    """)

    con.execute("""
        CREATE OR REPLACE TABLE simulated_digital_ledger AS
        SELECT * FROM digital_df
    """)


print("\nDigital Asset Reconciliation Lab created!")
print("Traditional records:", len(traditional_df))
print("Digital records:", len(digital_df))
print("Data type: SIMULATED")

