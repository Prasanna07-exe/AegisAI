
import json
from pathlib import Path

REPORT = Path("results/reports/cicids2017_feature_audit.json")

with REPORT.open(encoding="utf-8") as file:
    data = json.load(file)

files = data["files"]
columns = data["columns"]

print("\n========== ALL-DAYS FEATURE AUDIT ==========")
print("Files:", len(files))
print("Columns:", len(columns))

print("\nCONSTANT IN EVERY FILE:")
for column in columns:
    values = [
        report["columns"][column]["constant_candidate"]
        for report in files
    ]

    if all(values):
        print(column)

print("\nMISSING VALUES BY FILE:")
found = False

for report in files:
    for column, stats in report["columns"].items():
        if stats["missing"] > 0:
            found = True
            print(
                f"{report['file']} | {column}: "
                f"{stats['missing']}"
            )

if not found:
    print("None found.")

print("\nINFINITE VALUES BY FILE:")
found = False

for report in files:
    for column, stats in report["columns"].items():
        if stats["infinite"] > 0:
            found = True
            print(
                f"{report['file']} | {column}: "
                f"{stats['infinite']}"
            )

if not found:
    print("None found.")

print("\nCONSTANT CANDIDATES BY FILE:")

for report in files:
    constants = [
        column
        for column, stats in report["columns"].items()
        if stats["constant_candidate"]
    ]

    print(f"{report['file']}: {constants or 'None'}")

print("\nATTEMPTED CATEGORY COUNTS BY FILE:")

for report in files:
    stats = report["columns"].get("Attempted Category", {})
    print(f"{report['file']}: {stats.get('top_values', {})}")
