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

# Insight 5: Examine the association between market arrivals and modal price.
arrivals = "Arrivals (Tonnes)"
if arrivals not in df.columns:
    raise ValueError(f"Required column not found: {arrivals}")
plot_df = df.dropna(subset=[arrivals, PRICE]).copy()
plot_df = plot_df[plot_df[arrivals] >= 0]

plt.figure(figsize=(11, 7))
sns.scatterplot(data=plot_df, x=arrivals, y=PRICE, hue="Crop", alpha=0.45, s=25)
plt.xscale("symlog", linthresh=1)
plt.title("Market Arrivals vs Modal Price")
plt.xlabel("Arrivals (Tonnes, symmetric log scale)")
plt.ylabel("Modal Price (Rs./Quintal)")
plt.legend(title="Crop", bbox_to_anchor=(1.02, 1), loc="upper left")
save("05_market_arrivals_vs_modal_price.png")
