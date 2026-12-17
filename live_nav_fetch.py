
import requests
import pandas as pd
from pathlib import Path

project = Path("/content/Mutual_Fund_Analytics")
raw_path = project / "data" / "raw"
raw_path.mkdir(parents=True, exist_ok=True)

schemes = {
    "125497": "HDFC Top 100 Direct",
    "119551": "SBI Bluechip",
    "120503": "ICICI Bluechip",
    "118632": "Nippon Large Cap",
    "119092": "Axis Bluechip",
    "120841": "Kotak Bluechip"
}

for code, name in schemes.items():

    try:
        url = f"https://api.mfapi.in/mf/{code}"
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        result = response.json()

        df = pd.DataFrame(result["data"])

        df["date"] = pd.to_datetime(
            df["date"], format="%d-%m-%Y", errors="coerce"
        )
        df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
        df["scheme_code"] = code
        df["scheme_name"] = result["meta"]["scheme_name"]

        filename = raw_path / f"{code}_nav.csv"
        df.to_csv(filename, index=False)

        print(f"SUCCESS: {name} | Records: {len(df)}")

    except Exception as e:
        print(f"FAILED: {name} | Error: {e}")

print("\nNAV FETCH PROCESS COMPLETED!")
