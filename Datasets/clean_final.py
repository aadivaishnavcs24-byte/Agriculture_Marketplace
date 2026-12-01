import pandas as pd

df = pd.read_csv("final_karnataka_agriculture.csv")

print("Before:", len(df))

# Remove exact duplicate rows
df = df.drop_duplicates()

print("After:", len(df))
print("Removed:", 91731 - len(df))

# Save cleaned dataset
df.to_csv("final_karnataka_agriculture_clean.csv", index=False)

print("\nSaved as:")
print("final_karnataka_agriculture_clean.csv")