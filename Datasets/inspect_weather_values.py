import h5py

files = {
    "rainfall.nc": ("rain", "rain"),
    "max_temperature.nc": ("tmax", "tmax"),
    "min_temperature.nc": ("tmin", "tmin")
}

for file, (group, variable) in files.items():

    print("\n" + "=" * 60)
    print(file)

    with h5py.File(file, "r") as f:

        lat = f[f"{group}/lat"][:]
        lon = f[f"{group}/lon"][:]
        time = f[f"{group}/time"][:]

        print("Latitude:", lat)
        print("Longitude:", lon)
        print("Time:", time[:10])

        dataset = f[f"{group}/{variable}"]
        print("First weather values:")
        print(dataset[0, :, :])