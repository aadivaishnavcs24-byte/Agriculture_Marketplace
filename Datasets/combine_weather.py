import pandas as pd

rain = pd.read_csv("rainfall.csv")
tmax = pd.read_csv("max_temperature.csv")
tmin = pd.read_csv("min_temperature.csv")

# Rename columns
rain = rain.rename(columns={"rain": "Rainfall"})
tmax = tmax.rename(columns={"tmax": "Max_Temperature"})
tmin = tmin.rename(columns={"tmin": "Min_Temperature"})

# Make sure dates match
rain["time"] = pd.to_datetime(rain["time"])
tmax["time"] = pd.to_datetime(tmax["time"])
tmin["time"] = pd.to_datetime(tmin["time"])

# Combine using date + latitude + longitude
weather = rain.merge(
    tmax,
    on=["time", "lat", "lon"],
    how="outer"
)

weather = weather.merge(
    tmin,
    on=["time", "lat", "lon"],
    how="outer"
)

weather.to_csv("weather_combined.csv", index=False)

print("Rows:", len(weather))
print(weather.head())
print(weather.columns)