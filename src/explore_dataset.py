
import argparse
import json
from pathlib import Path

from preprocessing.dataset_loader import load_dataset
from preprocessing.data_validator import validate_dataset
from preprocessing.feature_inspector import (
    detect_label_column,
    inspect_features
)


def explore_dataset(file_path, label_column=None):
    print("\n========== AEGISAI DATASET EXPLORER ==========\n")

    print("[1/4] Loading dataset...")
    df = load_dataset(file_path)

    print("[2/4] Validating dataset...")
    validation_report = validate_dataset(df)

    if label_column is None:
        label_column = detect_label_column(df)

    print("[3/4] Inspecting features...")
    feature_report = inspect_features(df, label_column)

    report = {
        "dataset": str(file_path),
        "validation": validation_report,
        "features": feature_report
    }

    output_dir = Path("results/reports")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "dataset_quality_report.json"

    print("[4/4] Saving report...")
    with output_file.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\n========== DATASET SUMMARY ==========")
    print(f"Rows: {validation_report['total_rows']}")
    print(f"Columns: {validation_report['total_columns']}")
    print(f"Duplicates: {validation_report['duplicate_rows']}")
    print(f"Numeric features: {len(feature_report['numeric_features'])}")
    print(f"Categorical features: {len(feature_report['categorical_features'])}")
    print(f"Constant features: {len(feature_report['constant_features'])}")

    if label_column:
        print(f"Label column: {label_column}")
        print("\nClass distribution:")

        for label, count in feature_report["class_distribution"].items():
            print(f"{label}: {count}")
    else:
        print("Label column: Not detected. Specify it with --label-column.")

    print(f"\nReport saved to: {output_file}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="AegisAI Dataset Exploration Tool"
    )

    parser.add_argument(
        "--file",
        required=True,
        help="Path to CSV or Parquet dataset"
    )

    parser.add_argument(
        "--label-column",
        default=None,
        help="Name of the target label column"
    )

    args = parser.parse_args()

    explore_dataset(args.file, args.label_column)
