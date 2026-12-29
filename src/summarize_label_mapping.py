
from pathlib import Path
from collections import Counter
import json

import pandas as pd

from preprocessing.label_mapper import map_label


DATA_DIR = Path("data/interim/cicids2017_cleaned")
OUTPUT_FILE = Path("results/reports/cicids2017_label_mapping_report.json")
CHUNK_SIZE = 100_000


def main():
    files = sorted(DATA_DIR.rglob("*.csv.gz"))

    if not files:
        raise FileNotFoundError(
            f"No cleaned CSV files found in {DATA_DIR.resolve()}"
        )

    original_counts = Counter()
    family_counts = Counter()
    status_counts = Counter()
    attempted_counts = Counter()
    primary_family_counts = Counter()
    sensitivity_family_counts = Counter()

    total_rows = 0
    mappings = {}

    print("\n========== AEGISAI LABEL MAPPING AUDIT ==========\n")

    for file_path in files:
        print(f"Inspecting: {file_path.name}")

        for chunk in pd.read_csv(
            file_path,
            usecols=["Label"],
            chunksize=CHUNK_SIZE,
            compression="gzip",
            low_memory=False
        ):
            labels = (
                chunk["Label"]
                .fillna("<MISSING>")
                .astype(str)
                .str.strip()
            )

            counts = labels.value_counts()

            for label, count in counts.items():
                if label not in mappings:
                    mappings[label] = map_label(label)

                result = mappings[label]
                count = int(count)

                original_counts[label] += count
                family_counts[result["attack_family"]] += count
                status_counts[result["evaluation_status"]] += count
                attempted_counts[str(result["attempted"])] += count

                if result["evaluation_status"] == "INCLUDE_PRIMARY":
                    primary_family_counts[result["attack_family"]] += count

                if result["evaluation_status"] == "SENSITIVITY_ONLY":
                    sensitivity_family_counts[result["attack_family"]] += count

                total_rows += count

    unresolved = {
        label: count
        for label, count in original_counts.items()
        if mappings[label]["evaluation_status"] == "REVIEW_REQUIRED"
    }

    report = {
        "dataset": "CIC-IDS2017 Improved",
        "total_rows": total_rows,
        "original_label_counts": dict(original_counts),
        "attack_family_counts_including_attempted": dict(family_counts),
        "primary_eligible_family_counts": dict(primary_family_counts),
        "evaluation_status_counts": dict(status_counts),
        "attempted_counts": dict(attempted_counts),
        "unresolved_labels": unresolved,
        "mapping_definitions": mappings,
        "sensitivity_only_family_counts": dict(sensitivity_family_counts)
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\n========== MAPPING SUMMARY ==========")
    print(f"Total rows: {total_rows:,}")

    print("\nPrimary eligible attack families:")

    for family, count in sorted(primary_family_counts.items()):
        print(f"{family}: {count:,}")

    print("\nEvaluation statuses:")

    for status, count in sorted(status_counts.items()):
        print(f"{status}: {count:,}")

    print("\nSensitivity-only families:")

    for family, count in sorted(sensitivity_family_counts.items()):
        print(f"{family}: {count:,}")

    print("\nUnresolved labels:")

    if unresolved:
        for label, count in unresolved.items():
            print(f"{label}: {count:,}")
    else:
        print("None")

    print(f"\nReport saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
