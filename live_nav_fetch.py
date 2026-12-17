
import requests
import pandas as pd
import os

RAW_PATH = "data/raw"

os.makedirs(RAW_PATH, exist_ok=True)

BASE_URL = "https://api.mfapi.in/mf/"

def fetch_nav(code):

    url = BASE_URL + str(code)

    try:

        response = requests.get(url, timeout=30)
        response.raise_for_status()

        result = response.json()

        df = pd.DataFrame(result["data"])

        if df.empty:
            print(f"No records for {code}")
            return None

        df["amfi_code"] = int(code)
        df["scheme_name"] = result["meta"]["scheme_name"]
        df["fund_house"] = result["meta"]["fund_house"]

        df["date"] = pd.to_datetime(
            df["date"],
            format="%d-%m-%Y",
            errors="coerce"
        )

        df["nav"] = pd.to_numeric(
            df["nav"],
            errors="coerce"
        )

        print(f"Fetched {len(df)} records for {code}")

        return df

    except (requests.exceptions.RequestException, ValueError, KeyError) as e:

        print(f"Error fetching {code}: {e}")
        return None


# HDFC Top 100
hdfc_nav = fetch_nav(125497)

if hdfc_nav is not None:

    hdfc_nav.to_csv(
        f"{RAW_PATH}/live_nav_125497.csv",
        index=False
    )


# Five additional schemes
scheme_codes = [119551, 120503, 118632, 119092, 120841]

all_nav = []

for code in scheme_codes:

    df = fetch_nav(code)

    if df is not None:
        all_nav.append(df)


if all_nav:

    combined = pd.concat(all_nav, ignore_index=True)

    combined.to_csv(
        f"{RAW_PATH}/live_nav_5_schemes.csv",
        index=False
    )

    print("Five scheme NAV data saved successfully!")

print("LIVE NAV INGESTION COMPLETED!")
