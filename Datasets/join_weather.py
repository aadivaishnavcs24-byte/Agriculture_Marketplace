import pandas as pd
import numpy as np

# =========================
# 1. LOAD DATA
# =========================

mandi = pd.read_csv("karnataka_mandi.csv")

rainfall = pd.read_csv("rainfall.csv")
tmax = pd.read_csv("max_temperature.csv")
tmin = pd.read_csv("min_temperature.csv")

mandi["Reported Date"] = pd.to_datetime(mandi["Reported Date"])
rainfall["time"] = pd.to_datetime(rainfall["time"])
tmax["time"] = pd.to_datetime(tmax["time"])
tmin["time"] = pd.to_datetime(tmin["time"])


# =========================
# 2. DISTRICT COORDINATES
# =========================

district_coords = {
    "Bangalore": (12.9716, 77.5946),
    "Mysore": (12.2958, 76.6394),
    "Davangere": (14.4644, 75.9218),
    "Koppal": (15.3500, 76.1548),
    "Raichur": (16.2120, 77.3439),
    "Chikmagalur": (13.3153, 75.7754),
    "Dharwad": (15.4589, 75.0078),
    "Bagalkot": (16.1691, 75.6615),
    "Bijapur": (16.8302, 75.7100),
    "Chitradurga": (14.2306, 76.3980),
    "Belgaum": (15.8497, 74.4977),
    "Gadag": (15.4167, 75.6333),
    "Haveri": (14.7951, 75.3991),
    "Mangalore(Dakshin Kannad)": (12.9141, 74.8560),
    "Kolar": (13.1367, 78.1291),
    "Tumkur": (13.3392, 77.1017),
    "Hassan": (13.0068, 76.1004),
    "Kalburgi": (17.3297, 76.8343),
    "Madikeri(Kodagu)": (12.4244, 75.7382),
    "Bidar": (17.9133, 77.5301),
    "Shimoga": (13.9299, 75.5681),
    "Chamrajnagar": (11.9261, 76.9437),
    "Karwar(Uttar Kannad)": (14.8185, 74.1416),
    "Bellary": (15.1394, 76.9214),
    "Mandya": (12.5218, 76.8951),
    "Udupi": (13.3409, 74.7421)
}


# =========================
# 3. FIND NEAREST GRID
# =========================

def make_grid(df, value_column):

    valid = df.dropna(subset=[value_column])

    return valid[["lat", "lon"]].drop_duplicates().values


rain_grid = make_grid(rainfall, "rain")
tmax_grid = make_grid(tmax, "tmax")
tmin_grid = make_grid(tmin, "tmin")


def nearest_grid(lat, lon, grid):

    distances = (
        (grid[:, 0] - lat) ** 2 +
        (grid[:, 1] - lon) ** 2
    )

    index = np.argmin(distances)

    return grid[index][0], grid[index][1]


# =========================
# 4. CREATE DISTRICT → WEATHER GRID MAP
# =========================

mapping = {}

for district, (lat, lon) in district_coords.items():

    rain_lat, rain_lon = nearest_grid(
        lat, lon, rain_grid
    )

    max_lat, max_lon = nearest_grid(
        lat, lon, tmax_grid
    )

    min_lat, min_lon = nearest_grid(
        lat, lon, tmin_grid
    )

    mapping[district] = {
        "rain_lat": rain_lat,
        "rain_lon": rain_lon,
        "max_lat": max_lat,
        "max_lon": max_lon,
        "min_lat": min_lat,
        "min_lon": min_lon
    }

    print(
        district,
        "-> Rain:",
        rain_lat,
        rain_lon,
        "| Temp:",
        max_lat,
        max_lon
    )


# =========================
# 5. ADD GRID COORDINATES
# =========================

mandi["rain_lat"] = mandi["District Name"].map(
    lambda x: mapping[x]["rain_lat"]
)

mandi["rain_lon"] = mandi["District Name"].map(
    lambda x: mapping[x]["rain_lon"]
)

mandi["max_lat"] = mandi["District Name"].map(
    lambda x: mapping[x]["max_lat"]
)

mandi["max_lon"] = mandi["District Name"].map(
    lambda x: mapping[x]["max_lon"]
)

mandi["min_lat"] = mandi["District Name"].map(
    lambda x: mapping[x]["min_lat"]
)

mandi["min_lon"] = mandi["District Name"].map(
    lambda x: mapping[x]["min_lon"]
)


# =========================
# 6. JOIN RAINFALL
# =========================

final = mandi.merge(
    rainfall[
        ["time", "lat", "lon", "rain"]
    ],
    left_on=[
        "Reported Date",
        "rain_lat",
        "rain_lon"
    ],
    right_on=[
        "time",
        "lat",
        "lon"
    ],
    how="left"
)

final.rename(
    columns={"rain": "Rainfall"},
    inplace=True
)

final.drop(
    columns=["time", "lat", "lon"],
    inplace=True
)


# =========================
# 7. JOIN MAX TEMPERATURE
# =========================

final = final.merge(
    tmax[
        ["time", "lat", "lon", "tmax"]
    ],
    left_on=[
        "Reported Date",
        "max_lat",
        "max_lon"
    ],
    right_on=[
        "time",
        "lat",
        "lon"
    ],
    how="left"
)

final.rename(
    columns={"tmax": "Max_Temperature"},
    inplace=True
)

final.drop(
    columns=["time", "lat", "lon"],
    inplace=True
)


# =========================
# 8. JOIN MIN TEMPERATURE
# =========================

final = final.merge(
    tmin[
        ["time", "lat", "lon", "tmin"]
    ],
    left_on=[
        "Reported Date",
        "min_lat",
        "min_lon"
    ],
    right_on=[
        "time",
        "lat",
        "lon"
    ],
    how="left"
)

final.rename(
    columns={"tmin": "Min_Temperature"},
    inplace=True
)

final.drop(
    columns=["time", "lat", "lon"],
    inplace=True
)


# =========================
# 9. REMOVE GRID HELPER COLUMNS
# =========================

final.drop(
    columns=[
        "rain_lat",
        "rain_lon",
        "max_lat",
        "max_lon",
        "min_lat",
        "min_lon"
    ],
    inplace=True
)


# =========================
# 10. SAVE
# =========================

final.to_csv(
    "final_karnataka_agriculture.csv",
    index=False
)


# =========================
# 11. RESULTS
# =========================

print("\n=========================")
print("FINAL DATASET")
print("=========================")

print("Rows:", len(final))
print("Columns:", len(final.columns))

print("\nWeather coverage:")

print(
    final[
        [
            "Rainfall",
            "Max_Temperature",
            "Min_Temperature"
        ]
    ].notna().sum()
)

print("\nComplete weather observations:")

complete = final[
    [
        "Rainfall",
        "Max_Temperature",
        "Min_Temperature"
    ]
].notna().all(axis=1)

print(complete.sum())

print("\nSaved as:")
print("final_karnataka_agriculture.csv")