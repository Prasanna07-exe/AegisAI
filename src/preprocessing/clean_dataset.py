
from pathlib import Path
from collections import Counter
import json

import numpy as np
import pandas as pd


RAW_DIR = Path("data/raw/CICIDS2017_improved")
OUTPUT_DIR = Path("data/interim/cicids2017_cleaned")
REPORT_PATH = Path("results/reports/cicids2017_cleaning_report.json")

CHUNK_SIZE = 100_000

RATE_FEATURES = [
    "Flow Bytes/s",
    "Flow Packets/s"
]


def clean_chunk(df):
    df = df.copy()

    numeric_columns = df.select_dtypes(include=np.number).columns

    infinite_counts = {}

    for column in numeric_columns:
        mask = np.isinf(df[column])
        count = int(mask.sum())

        if count > 0:
            infinite_counts[column] = count
            df.loc[mask, column] = np.nan

    return df, infinite_counts


def process_file(file_path):
    day = file_path.stem.lower()
    output_dir = OUTPUT_DIR / f"day={day}"
    output_dir.mkdir(parents=True, exist_ok=True)

    total_rows = 0
    total_missing = Counter()
    total_infinite = Counter()
    output_files = []

    print(f"\nProcessing {file_path.name}...")

    for index, chunk in enumerate(
        pd.read_csv(
            file_path,
            chunksize=CHUNK_SIZE,
            low_memory=False
        )
    ):
        total_rows += len(chunk)

        chunk["source_day"] = day

        original_missing = chunk.isna().sum()

        cleaned, infinite_counts = clean_chunk(chunk)

        for column, count in original_missing.items():
            total_missing[column] += int(count)

        total_infinite.update(infinite_counts)

        output_file = output_dir / f"part-{index:05d}.csv.gz"

        cleaned.to_csv(
            output_file,
            index=False,
            compression="gzip"
        )

        output_files.append(str(output_file))

        print(
            f"  Chunk {index + 1}: "
            f"{len(cleaned):,} rows saved"
        )

    return {
        "source_file": file_path.name,
        "source_day": day,
        "rows_processed": total_rows,
        "output_parts": len(output_files),
        "missing_values": dict(total_missing),
        "infinite_values_replaced": dict(total_infinite),
        "output_directory": str(output_dir)
    }


def main():
    if not RAW_DIR.exists():
        raise FileNotFoundError(
            f"Raw dataset directory not found: {RAW_DIR.resolve()}"
        )

    csv_files = sorted(RAW_DIR.glob("*.csv"))

    if not csv_files:
        raise FileNotFoundError("No CSV files found.")

    reports = []

    for file_path in csv_files:
        reports.append(process_file(file_path))

    total_rows = sum(
        report["rows_processed"] for report in reports
    )

    combined_infinite = Counter()

    for report in reports:
        combined_infinite.update(
            report["infinite_values_replaced"]
        )

    final_report = {
        "dataset": "CIC-IDS2017 Improved",
        "processing": {
            "chunk_size": CHUNK_SIZE,
            "infinity_handling": "Replaced with NaN",
            "imputation": "Not performed",
            "feature_removal": "Not performed",
            "label_modification": "Not performed",
            "original_files_modified": False
        },
        "total_rows_processed": total_rows,
        "total_infinite_values_replaced": dict(combined_infinite),
        "daily_reports": reports
    }

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with REPORT_PATH.open("w", encoding="utf-8") as file:
        json.dump(final_report, file, indent=4)

    print("\n========== CLEANING SUMMARY ==========")
    print(f"Total rows processed: {total_rows:,}")
    print(f"Infinite values replaced: {dict(combined_infinite)}")
    print(f"Report: {REPORT_PATH}")
    print(f"Processed data: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
