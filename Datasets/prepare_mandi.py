import pandas as pd

files = [
    "Ground Nut Seed.csv",
    "Jowar(Sorghum).csv",
    "Maize.csv",
    "Ragi (Finger Millet).csv",
    "Rice.csv",
    "Soyabean.csv"
]

all_data = []

for file in files:
    print("Reading:", file)

    df = pd.read_csv(file)

    # Karnataka only
    df = df[df["State Name"] == "Karnataka"].copy()

    # Date conversion
    df["Reported Date"] = pd.to_datetime(df["Reported Date"])

    # 2019-2024 only
    df = df[
        (df["Reported Date"] >= "2019-01-01") &
        (df["Reported Date"] <= "2024-12-31")
    ]

    # Add crop name
    df["Crop"] = file.replace(".csv", "")

    all_data.append(df)

# Combine all 6 crops
mandi = pd.concat(all_data, ignore_index=True)

# Save
mandi.to_csv("karnataka_mandi.csv", index=False)

print("\n========================")
print("KARNATAKA MANDI DATA")
print("========================")

print("Total rows:", len(mandi))

print("\nRows by crop:")
print(mandi["Crop"].value_counts())

print("\nDate range:")
print(mandi["Reported Date"].min(), "to", mandi["Reported Date"].max())

print("\nSaved as: karnataka_mandi.csv")