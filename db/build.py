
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

download_folder = "data/sec_downloads"
os.makedirs(download_folder, exist_ok=True)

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
