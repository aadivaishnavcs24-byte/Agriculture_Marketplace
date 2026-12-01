import pandas as pd

df = pd.read_csv("final_karnataka_agriculture.csv")

print("\n========== BASIC INFO ==========")
print("Rows:", len(df))
print("Columns:", len(df.columns))

print("\n========== COLUMNS ==========")
print(df.columns.tolist())

print("\n========== MISSING VALUES ==========")
print(df.isna().sum())

print("\n========== DUPLICATES ==========")
print("Duplicate rows:", df.duplicated().sum())

print("\n========== CROPS ==========")
print(df["Crop"].value_counts())

print("\n========== DATE RANGE ==========")
print(df["Reported Date"].min())
print(df["Reported Date"].max())

print("\n========== DISTRICTS ==========")
print("Number of districts:", df["District Name"].nunique())

print("\n========== MARKETS ==========")
print("Number of markets:", df["Market Name"].nunique())

print("\n========== PRICE SUMMARY ==========")
print(df[[
    "Min Price (Rs./Quintal)",
    "Max Price (Rs./Quintal)",
    "Modal Price (Rs./Quintal)"
]].describe())

print("\n========== ARRIVAL SUMMARY ==========")
print(df["Arrivals (Tonnes)"].describe())

print("\n========== FIRST 5 ROWS ==========")
print(df.head().to_string())