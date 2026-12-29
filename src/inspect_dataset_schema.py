
from pathlib import Path
from collections import Counter
import json

import pandas as pd


DATA_DIR = Path("data/raw/CICIDS2017_improved")
OUTPUT_FILE = Path("results/reports/cicids2017_schema_report.json")
CHUNK_SIZE = 100_000

LABEL_NAMES = {"label", "class", "category", "attack"}


def find_label_column(columns):
    for column in columns:
        if column.strip().lower() in LABEL_NAMES:
            return column
    return None


def inspect_csv(file_path):
    print(f"\nInspecting: {file_path.name}")

    row_count = 0
    label_counts = Counter()
    missing_counts = Counter()
    column_types = {}
    label_column = None
    columns = None

    for chunk in pd.read_csv(
        file_path,
        chunksize=CHUNK_SIZE,
        low_memory=False
    ):
        if columns is None:
            columns = list(chunk.columns)
            label_column = find_label_column(columns)

        row_count += len(chunk)

        for column, count in chunk.isna().sum().items():
            missing_counts[column] += int(count)

        for column, dtype in chunk.dtypes.items():
            column_types[column] = str(dtype)

        if label_column:
            labels = (
                chunk[label_column]
                .fillna("<MISSING>")
                .astype(str)
                .str.strip()
            )
            label_counts.update(labels.value_counts().to_dict())

    return {
        "file": file_path.name,
        "rows": row_count,
        "columns": columns or [],
        "column_count": len(columns) if columns else 0,
        "label_column": label_column,
        "label_distribution": dict(label_counts),
        "missing_values": {
            column: count
            for column, count in missing_counts.items()
            if count > 0
        },
        "column_types": column_types
    }


def main():
    if not DATA_DIR.exists():
        raise FileNotFoundError(
            f"Dataset directory not found: {DATA_DIR.resolve()}"
        )

    csv_files = sorted(DATA_DIR.glob("*.csv"))

    if not csv_files:
        raise FileNotFoundError(
            f"No CSV files found inside {DATA_DIR.resolve()}"
        )

    reports = []

    for file_path in csv_files:
        reports.append(inspect_csv(file_path))

    reference_columns = reports[0]["columns"]

    for report in reports:
        report["schema_matches_first_file"] = (
            report["columns"] == reference_columns
        )

    total_rows = sum(report["rows"] for report in reports)

    combined_labels = Counter()

    for report in reports:
        combined_labels.update(report["label_distribution"])

    final_report = {
        "dataset": "CIC-IDS2017 Improved",
        "total_files": len(reports),
        "total_rows": total_rows,
        "daily_files": reports,
        "combined_label_distribution": dict(combined_labels),
        "all_schemas_match": all(
            report["schema_matches_first_file"]
            for report in reports
        )
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(final_report, file, indent=4)

    print("\n========== CIC-IDS2017 SCHEMA SUMMARY ==========")
    print(f"Files inspected: {len(reports)}")
    print(f"Total records: {total_rows:,}")
    print(f"All schemas match: {final_report['all_schemas_match']}")

    print("\nCombined label distribution:")

    for label, count in sorted(combined_labels.items()):
        print(f"{label}: {count:,}")

    print(f"\nReport saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
