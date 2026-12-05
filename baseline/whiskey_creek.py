"""Reduce the Whiskey Creek Shellfish Hatchery record (Netarts Bay, 2014-2019) to hourly means.

Usage:
    python3 baseline/whiskey_creek.py [path/to/WCSH_Data]

Source: Fairchild, W. (2021) Carbonate measurements from Whiskey Creek Shellfish Hatchery in
Netarts Bay, OR from 2014-2019 (Version 1) [Dataset]. Oregon State University.
https://doi.org/10.7267/9z903634r (public domain). The archive sits behind a bot check, so
download it by hand and unpack it to baseline/whiskey-creek/WCSH_Data (not committed, 240 MB).

Reads the six WCSH_HiRes_<year> files (30-second medians of intake-water temperature and
salinity from a SeaBird SBE45; tab-separated; DOY is the 1-based decimal day of year in UTC,
so 1.5 is 1 January 12:00) and writes baseline/whiskey-creek/whiskey_creek_hourly.csv, which
is committed and is what baseline/history.py reads for the Netarts baseline.

An hour is kept when it has at least MIN_SAMPLES readings (10 minutes of data). Temperature
and salinity are filtered separately to the same plausible ranges the live ingest uses.
"""
from __future__ import annotations

import csv
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "whiskey-creek" / "whiskey_creek_hourly.csv"
MIN_SAMPLES = 20
RANGES = {"TSG_T": (-2, 40), "TSG_S": (0, 42)}


def _num(s: str):
    try:
        v = float(s)
    except ValueError:
        return None
    return None if v != v else v


def hourly(path: Path) -> dict[str, dict[str, list[float]]]:
    """{YYYY-MM-DDTHH:00: {"TSG_T": [...], "TSG_S": [...]}} for one HiRes file."""
    hours: dict[str, dict[str, list[float]]] = defaultdict(lambda: {"TSG_T": [], "TSG_S": []})
    with path.open(newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            doy, year = _num(row["DOY"]), _num(row["Year"])
            if doy is None or year is None:
                continue
            t = datetime(int(year), 1, 1, tzinfo=timezone.utc) + timedelta(days=doy - 1)
            key = t.strftime("%Y-%m-%dT%H:00")
            for col, (lo, hi) in RANGES.items():
                v = _num(row[col])
                if v is not None and lo <= v <= hi:
                    hours[key][col].append(v)
    return hours


def reduce(files: list[Path]) -> list[tuple[str, float | None, float | None]]:
    rows = []
    for path in sorted(files):
        for key, cols in sorted(hourly(path).items()):
            temp, sal = (round(sum(v) / len(v), 2) if len(v) >= MIN_SAMPLES else None
                         for v in (cols["TSG_T"], cols["TSG_S"]))
            if temp is not None or sal is not None:
                rows.append((key, temp, sal))
    return rows


def main() -> int:
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "whiskey-creek" / "WCSH_Data"
    files = list(src.rglob("WCSH_HiRes_20??"))
    if not files:
        print(f"No WCSH_HiRes_<year> files under {src}", file=sys.stderr)
        return 1
    rows = reduce(files)
    with OUT.open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["time_utc", "water_temp_c", "salinity_psu"])
        w.writerows((t, "" if a is None else a, "" if b is None else b) for t, a, b in rows)
    print(f"{len(rows)} hours from {len(files)} files -> {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
