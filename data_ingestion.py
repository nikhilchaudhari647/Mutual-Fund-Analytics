
import pandas as pd
import os
from pathlib import Path

# Project paths
project_path = Path("/content/Mutual_Fund_Analytics")
data_path = project_path / "data" / "raw"

# Load all CSV datasets
csv_files = sorted(data_path.glob("*.csv"))

print("Total CSV files found:", len(csv_files))

datasets = {}

for file in csv_files:

    print("\n" + "=" * 60)
    print("DATASET:", file.name)
    print("=" * 60)

    df = pd.read_csv(file)

    datasets[file.stem] = df

    print("\nShape:")
    print(df.shape)

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\nEmpty Columns:")
    print(df.columns[df.isnull().all()].tolist())

print("\nAll datasets loaded successfully!")
