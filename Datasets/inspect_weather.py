import xarray as xr

files = [
    "rainfall.nc",
    "max_temperature.nc",
    "min_temperature.nc"
]

for file in files:
    print("\n" + "=" * 60)
    print(file)
    print("=" * 60)

    ds = xr.open_dataset(file)

    print(ds)
    print("\nDimensions:")
    print(ds.dims)

    print("\nVariables:")
    print(list(ds.data_vars))

    print("\nCoordinates:")
    print(list(ds.coords))

    ds.close()