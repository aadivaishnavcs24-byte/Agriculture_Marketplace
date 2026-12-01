import h5py

for file, group in [
    ("rainfall.nc", "rain"),
    ("max_temperature.nc", "tmax"),
    ("min_temperature.nc", "tmin")
]:
    print("\n", file)

    with h5py.File(file, "r") as f:
        time = f[f"{group}/time"]

        print("values:", time[:10])
        print("attributes:")

        for key, value in time.attrs.items():
            print(" ", key, ":", value)