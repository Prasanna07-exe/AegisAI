
from pathlib import Path
import pandas as pd
import numpy as np
import json

DATA_DIR = Path("data/interim/cicids2017_cleaned")
REPORT_PATH = Path("results/reports/model_feature_quality.json")
CHUNK_SIZE = 100_000

excluded = {
    "id", "Flow ID", "Src IP", "Dst IP", "Timestamp",
    "Label", "Attempted Category", "source_day"
}

stats = {}
total_rows = 0
protocol_values = set()
daily_rows = {}

for file in sorted(DATA_DIR.glob("day=*/*.csv.gz")):
    day = file.parent.name.replace("day=", "")
    print(f"Auditing {file}")

    for chunk in pd.read_csv(file, compression="gzip", chunksize=CHUNK_SIZE):
        total_rows += len(chunk)
        daily_rows[day] = daily_rows.get(day, 0) + len(chunk)

        for col in chunk.columns:
            if col in excluded:
                continue

            if col not in stats:
                stats[col] = {
                    "missing": 0,
                    "non_numeric": 0,
                    "min": None,
                    "max": None,
                    "nonzero": 0,
                    "rows": 0
                }

            s = chunk[col]
            stats[col]["rows"] += len(s)
            stats[col]["missing"] += int(s.isna().sum())

            if col == "Protocol":
                protocol_values.update(
                    s.dropna().astype(str).unique().tolist()
                )

            numeric = pd.to_numeric(s, errors="coerce")
            stats[col]["non_numeric"] += int(
                (s.notna() & numeric.isna()).sum()
            )

            valid = numeric.replace([np.inf, -np.inf], np.nan).dropna()

            if not valid.empty:
                current_min = float(valid.min())
                current_max = float(valid.max())

                stats[col]["min"] = (
                    current_min if stats[col]["min"] is None
                    else min(stats[col]["min"], current_min)
                )
                stats[col]["max"] = (
                    current_max if stats[col]["max"] is None
                    else max(stats[col]["max"], current_max)
                )
                stats[col]["nonzero"] += int((valid != 0).sum())

report = {
    "total_rows": total_rows,
    "daily_rows": daily_rows,
    "feature_count": len(stats),
    "protocol_values": sorted(protocol_values),
    "features": stats
}

REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
REPORT_PATH.write_text(json.dumps(report, indent=2))

print("\nTOTAL ROWS:", total_rows)
print("FEATURE COUNT:", len(stats))
print("PROTOCOL VALUES:", sorted(protocol_values))
print("REPORT SAVED:", REPORT_PATH)

print("\nFEATURES WITH MISSING VALUES:")
for col, data in stats.items():
    if data["missing"] > 0:
        print(col, data["missing"])

print("\nFEATURES WITH NON-NUMERIC VALUES:")
for col, data in stats.items():
    if data["non_numeric"] > 0:
        print(col, data["non_numeric"])

print("\nCONSTANT OR ALL-ZERO FEATURES:")
for col, data in stats.items():
    if data["min"] == data["max"]:
        print(col, "constant:", data["min"])
