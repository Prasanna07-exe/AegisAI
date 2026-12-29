
from pathlib import Path
from collections import Counter
import json

import numpy as np
import pandas as pd


DATA_DIR = Path("data/raw/CICIDS2017_improved")
OUTPUT_FILE = Path("results/reports/cicids2017_feature_audit.json")
CHUNK_SIZE = 100_000

IDENTIFIER_COLUMNS = {
    "id", "flow id"
}

METADATA_COLUMNS = {
    "src ip", "dst ip", "timestamp"
}

LABEL_COLUMNS = {
    "label", "attempted category"
}

PORT_COLUMNS = {
    "src port", "dst port"
}


def initial_recommendation(column):
    name = column.strip().lower()

    if name in LABEL_COLUMNS:
        return "EXCLUDE - target or label metadata"

    if name in IDENTIFIER_COLUMNS:
        return "EXCLUDE - identifier"

    if name in METADATA_COLUMNS:
        return "RETAIN SEPARATELY - metadata"

    if name in PORT_COLUMNS:
        return "REVIEW - possible predictive shortcut"

    return "CANDIDATE - investigate before training"


def audit_file(file_path):
    print(f"\nAuditing: {file_path.name}")

    stats = {}
    row_count = 0

    for chunk in pd.read_csv(
        file_path,
        chunksize=CHUNK_SIZE,
        low_memory=False
    ):
        row_count += len(chunk)

        for column in chunk.columns:
            series = chunk[column]

            if column not in stats:
                stats[column] = {
                    "dtype": str(series.dtype),
                    "missing": 0,
                    "infinite": 0,
                    "min": None,
                    "max": None,
                    "constant_candidate": None,
                    "top_values": Counter()
                }

            current = stats[column]
            current["missing"] += int(series.isna().sum())

            if pd.api.types.is_numeric_dtype(series):
                numeric = series.dropna()

                if not numeric.empty:
                    finite_mask = np.isfinite(numeric)
                    current["infinite"] += int((~finite_mask).sum())

                    finite = numeric[finite_mask]

                    if not finite.empty:
                        chunk_min = float(finite.min())
                        chunk_max = float(finite.max())

                        if current["min"] is None:
                            current["min"] = chunk_min
                            current["max"] = chunk_max
                        else:
                            current["min"] = min(
                                current["min"], chunk_min
                            )
                            current["max"] = max(
                                current["max"], chunk_max
                            )

            if column.strip().lower() in {
                "protocol", "src port", "dst port",
                "label", "attempted category"
            }:
                values = (
                    series.astype("string")
                    .fillna("<MISSING>")
                    .value_counts()
                )

                current["top_values"].update(
                    values.head(20).to_dict()
                )

    for column, values in stats.items():
        minimum = values["min"]
        maximum = values["max"]

        values["constant_candidate"] = (
            minimum is not None
            and maximum is not None
            and minimum == maximum
        )

        values["top_values"] = dict(
            values["top_values"].most_common(20)
        )

        values["recommendation"] = initial_recommendation(column)

    return {
        "file": file_path.name,
        "rows": row_count,
        "columns": stats
    }


def main():
    if not DATA_DIR.exists():
        raise FileNotFoundError(
            f"Dataset directory not found: {DATA_DIR.resolve()}"
        )

    csv_files = sorted(DATA_DIR.glob("*.csv"))

    if not csv_files:
        raise FileNotFoundError("No CSV files found.")

    reports = []

    for file_path in csv_files:
        reports.append(audit_file(file_path))

    first_columns = list(reports[0]["columns"])

    all_schemas_match = all(
        list(report["columns"]) == first_columns
        for report in reports
    )

    final_report = {
        "dataset": "CIC-IDS2017 Improved",
        "total_files": len(reports),
        "all_schemas_match": all_schemas_match,
        "column_count": len(first_columns),
        "columns": first_columns,
        "files": reports
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(final_report, file, indent=4)

    print("\n========== FEATURE AUDIT SUMMARY ==========")
    print(f"Files: {len(reports)}")
    print(f"Columns: {len(first_columns)}")
    print(f"All schemas match: {all_schemas_match}")

    print("\nColumn recommendations:")

    for column in first_columns:
        print(f"{column}: {initial_recommendation(column)}")

    print(f"\nFull report saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
