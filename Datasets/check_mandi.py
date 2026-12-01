import pandas as pd
import glob
import os

# Find commodity CSV files
files = [
    f for f in glob.glob("*.csv")
    if f in [
        "Ground Nut Seed.csv",
        "Jowar(Sorghum).csv",
        "Maize.csv",
        "Ragi (Finger Millet).csv",
        "Rice.csv",
        "Soyabean.csv"
    ]
]

print("CSV files found:")
for file in files:
    print("-", file)

all_data = []

for file in files:
    print(f"\nReading {file}...")

    df = pd.read_csv(file)

    commodity = os.path.splitext(os.path.basename(file))[0]
    df["Commodity"] = commodity

    all_data.append(df)

# Combine all 6 commodities
mandi = pd.concat(all_data, ignore_index=True)

print("\nTotal rows:", len(mandi))

# Filter Karnataka
karnataka = mandi[
    mandi["State Name"].astype(str).str.strip().str.lower() == "karnataka"
].copy()

# Convert date
karnataka["Reported Date"] = pd.to_datetime(
    karnataka["Reported Date"],
    errors="coerce"
)

# Filter 2019-2024
karnataka = karnataka[
    (karnataka["Reported Date"] >= "2019-01-01") &
    (karnataka["Reported Date"] <= "2024-12-31")
].copy()

print("\nKarnataka rows from 2019-2024:", len(karnataka))

# Commodities
print("\nRows per commodity:")
print(karnataka["Commodity"].value_counts())

# District information
print("\nNumber of Karnataka districts:", 
      karnataka["District Name"].nunique())

print("\nKarnataka districts:")
print(karnataka["District Name"].unique())

# Market information
print("\nNumber of Karnataka markets:", 
      karnataka["Market Name"].nunique())

print("\nFirst 50 Karnataka markets:")
print(karnataka["Market Name"].unique()[:50])