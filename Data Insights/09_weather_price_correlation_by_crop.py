from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (11, 7)
plt.rcParams["savefig.dpi"] = 300

HERE = Path(__file__).resolve().parent
CANDIDATES = [
    HERE / "final_karnataka_agriculture.csv",
    HERE / "DEV-AAT FINAL DATASET.csv",
    HERE / "final_dataset.csv",
    HERE / "data" / "final_dataset.csv",
    HERE / "Datasets" / "final_karnataka_agriculture.csv",
    HERE.parent / "final_karnataka_agriculture.csv",
    HERE.parent / "data" / "final_dataset.csv",
    HERE.parent / "Datasets" / "final_karnataka_agriculture.csv",
]

DATA_PATH = next((p for p in CANDIDATES if p.exists()), None)
if DATA_PATH is None:
    raise FileNotFoundError(
        "Dataset not found. Put final_karnataka_agriculture.csv or "
        "DEV-AAT FINAL DATASET.csv in this folder, or update CANDIDATES."
    )

df = pd.read_csv(DATA_PATH)
df.columns = df.columns.str.strip()

required = ["Crop", "District Name", "Reported Date", "Modal Price (Rs./Quintal)"]
missing = [c for c in required if c not in df.columns]
if missing:
    raise ValueError(f"Missing required columns: {missing}. Found: {list(df.columns)}")

df["Reported Date"] = pd.to_datetime(df["Reported Date"], errors="coerce")
for col in [
    "Arrivals (Tonnes)", "Modal Price (Rs./Quintal)",
    "Rainfall", "Max_Temperature", "Min_Temperature"
]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=["Crop", "District Name", "Reported Date",
                       "Modal Price (Rs./Quintal)"]).copy()
df = df[df["Modal Price (Rs./Quintal)"] > 0].copy()
df["Year"] = df["Reported Date"].dt.year
df["Month"] = df["Reported Date"].dt.month
df["Period"] = df["Reported Date"].dt.to_period("M")

PRICE = "Modal Price (Rs./Quintal)"
OUT = HERE / "graphs"
OUT.mkdir(exist_ok=True)

def save(name):
    plt.tight_layout()
    plt.savefig(OUT / name, bbox_inches="tight")
    plt.close()
    print(f"Saved: {OUT / name}")

print(f"Loaded {DATA_PATH} — {df.shape[0]:,} rows, {df.shape[1]} columns")

# Insight 9: Compare Pearson correlations between each weather variable and price.
weather = ["Rainfall", "Max_Temperature", "Min_Temperature"]
available = [c for c in weather if c in df.columns]
if not available:
    raise ValueError("No weather columns found in the dataset.")

rows = []
for crop, group in df.groupby("Crop"):
    row = {"Crop": crop}
    for col in available:
        pair = group[[col, PRICE]].dropna()
        row[col] = pair[col].corr(pair[PRICE]) if len(pair) >= 3 and pair[col].nunique() > 1 else np.nan
    rows.append(row)

corr = pd.DataFrame(rows).set_index("Crop")
corr.to_csv(OUT / "09_weather_price_correlation_by_crop.csv")

plt.figure(figsize=(10, 7))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm",
            center=0, vmin=-1, vmax=1, linewidths=0.5)
plt.title("Weather–Modal Price Pearson Correlation by Crop")
plt.xlabel("Weather Variable")
plt.ylabel("Crop")
save("09_weather_price_correlation_by_crop.png")
