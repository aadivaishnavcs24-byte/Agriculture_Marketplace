import xarray as xr
import pandas as pd

files = {
    "rainfall.nc": "rain",
    "max_temperature.nc": "tmax",
    "min_temperature.nc": "tmin"
}

for file, variable in files.items():

    print(f"Processing {file}...")

    ds = xr.open_dataset(file, engine="netcdf4", group=variable)

    df = ds[variable].to_dataframe().reset_index()

    print(df.head())
    print(df.columns)

    output = file.replace(".nc", ".csv")
    df.to_csv(output, index=False)

    print(f"Saved: {output}")