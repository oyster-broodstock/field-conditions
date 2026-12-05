# Whiskey Creek Shellfish Hatchery record, Netarts Bay, 2014–2019

`whiskey_creek_hourly.csv` holds hourly means of intake-water temperature (°C) and salinity
at Whiskey Creek Shellfish Hatchery (45.403 N, 123.944 W) on the east shore of Netarts Bay.
It is the Netarts Bay temperature baseline (`web/baseline/netarts.json`).

Source: Fairchild, W. (2021) *Carbonate measurements from Whiskey Creek Shellfish Hatchery in
Netarts Bay, OR from 2014-2019* (Version 1) [Dataset]. Oregon State University.
https://doi.org/10.7267/9z903634r. Public domain. Described in Fairchild and Hales (2021),
Front. Mar. Sci. 7:590236.

## How the file was made

`python3 baseline/whiskey_creek.py` averages the six `WCSH_HiRes_<year>` files (30-second
medians from a SeaBird SBE45 on the hatchery intake line) to the hour, in UTC. An hour needs
at least 10 minutes of readings. Checked against the authors' own hourly composite: 26,431
shared hours, mean difference 0.00 °C, median absolute difference 0.04 °C.

The raw download (240 MB) is not committed. The archive is behind a bot check, so download it
by hand and unpack it to `baseline/whiskey-creek/WCSH_Data/` to rebuild.

## Things to know

- Coverage of hours by year: 2014 57% (starts 9 May), 2015 84%, 2016 59%, 2017 71%,
  2018 75%, 2019 54%. The authors masked outliers and system faults.
- The hatchery shuts down in early to mid fall, so October and November are the thinnest
  months.
- The intake sits about 0.5 m above the bottom in about 2 m of water, and the sensor is in a
  laboratory at the end of the intake pipe, not in the bay itself.
- Salinity is in the file but is not yet used; the baselines cover temperature only.
