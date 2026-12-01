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

# Insight 8: Compare median modal price across rainfall ranges for each crop.
if "Rainfall" not in df.columns:
    raise ValueError("Required weather column 'Rainfall' was not found.")
rain = df.dropna(subset=["Rainfall", PRICE]).copy()

def make_bins(s):
    n = min(8, s.nunique())
    if n < 2:
        return pd.Series(np.nan, index=s.index)
    return pd.qcut(s.rank(method="first"), q=n, labels=False, duplicates="drop")

rain["Rainfall_Bin"] = rain.groupby("Crop")["Rainfall"].transform(make_bins)
summary = (
    rain.dropna(subset=["Rainfall_Bin"])
    .groupby(["Crop", "Rainfall_Bin"])
    .agg(Median_Rainfall=("Rainfall", "median"),
         Median_Modal_Price=(PRICE, "median"),
         Observations=(PRICE, "size"))
    .reset_index()
)
summary = summary[summary["Observations"] >= 20]
summary.to_csv(OUT / "08_rainfall_vs_modal_price_by_crop.csv", index=False)

if summary.empty:
    raise ValueError("No rainfall bins had at least 20 observations. Check data coverage.")
plt.figure(figsize=(12, 7))
sns.lineplot(data=summary, x="Median_Rainfall", y="Median_Modal_Price",
             hue="Crop", marker="o")
plt.title("Rainfall vs Median Modal Price by Crop")
plt.xlabel("Median Rainfall (original weather-data units)")
plt.ylabel("Median Modal Price (Rs./Quintal)")
plt.legend(title="Crop", bbox_to_anchor=(1.02, 1), loc="upper left")
save("08_rainfall_vs_modal_price_by_crop.png")
