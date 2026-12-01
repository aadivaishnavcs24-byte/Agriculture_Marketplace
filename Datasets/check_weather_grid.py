import pandas as pd

weather = pd.read_csv("weather_combined.csv")

# Remove rows where all weather values are missing
valid = weather.dropna(
    subset=["Rainfall", "Max_Temperature", "Min_Temperature"],
    how="all"
)

print("Total weather rows:", len(weather))
print("Rows with weather data:", len(valid))

print("\nLatitude range:")
print(valid["lat"].min(), "to", valid["lat"].max())

print("\nLongitude range:")
print(valid["lon"].min(), "to", valid["lon"].max())

print("\nWeather grid points:")
print(
    valid[["lat", "lon"]]
    .drop_duplicates()
    .sort_values(["lat", "lon"])
    .to_string(index=False)
)