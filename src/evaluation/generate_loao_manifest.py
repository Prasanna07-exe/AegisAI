from pathlib import Path
import re
import sys

import numpy as np
import pandas as pd

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1])
)

from preprocessing.label_mapper import map_label


DATA_DIR = Path("data/interim/cicids2017_cleaned")
OUTPUT_DIR = Path("results/manifests")
OUTPUT_FILE = OUTPUT_DIR / "loao_split_manifest.csv.gz"

CHUNK_SIZE = 100_000
RANDOM_SEED = 42

PRIMARY_FAMILIES = [
    "DDoS",
    "DoS",
    "Port Scan",
    "Brute Force",
]

TRAIN_RATIO = 0.70
VALIDATION_RATIO = 0.15


def make_slug(family):
    return re.sub(r"[^a-z0-9]+", "_", family.lower()).strip("_")


def assign_benign_splits(labels, rng):
    """
    Assign benign records to train/validation/test.
    The assignment is stratified by capture day because this
    function is called separately for each day.
    """
    n = len(labels)
    indices = rng.permutation(n)

    n_train = int(n * TRAIN_RATIO)
    n_validation = int(n * VALIDATION_RATIO)

    assignments = np.full(n, "test", dtype=object)

    assignments[indices[:n_train]] = "train"

    assignments[
        indices[n_train:n_train + n_validation]
    ] = "validation"

    return assignments


def main():
    files = sorted(DATA_DIR.rglob("*.csv.gz"))

    if not files:
        raise FileNotFoundError(
            f"No cleaned CSV files found in {DATA_DIR.resolve()}"
        )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    if OUTPUT_FILE.exists():
        OUTPUT_FILE.unlink()

    rng = np.random.default_rng(RANDOM_SEED)

    # Stable row numbering within each capture day.
    day_offsets = {}

    # Store benign row assignments so they remain identical
    # across every LOAO fold.
    benign_assignments = {}

    total_rows = 0
    first_write = True

    print("\n========== AEGISAI LOAO MANIFEST GENERATION ==========\n")

    for file_path in files:
        day = file_path.parent.name.replace("day=", "")
        print(f"Processing: {file_path}")

        for chunk in pd.read_csv(
            file_path,
            compression="gzip",
            chunksize=CHUNK_SIZE,
            low_memory=False
        ):
            if "Label" not in chunk.columns:
                raise ValueError(f"Label column missing in {file_path}")

            start = day_offsets.get(day, 0)
            end = start + len(chunk)

            row_numbers = np.arange(start, end)
            day_offsets[day] = end

            labels = chunk["Label"].fillna("<MISSING>").astype(str).str.strip()

            mapped = labels.map(map_label)

            families = mapped.map(lambda x: x["attack_family"])
            statuses = mapped.map(lambda x: x["evaluation_status"])
            attempted = mapped.map(lambda x: x["attempted"])

            manifest = pd.DataFrame({
                "row_id": [
                    f"{day}:{i}" for i in row_numbers
                ],
                "source_day": day,
                "source_file": file_path.name,
                "row_in_day": row_numbers,
                "original_label": labels,
                "attack_family": families,
                "attempted": attempted,
                "evaluation_status": statuses,
            })

            # Assign benign partitions once, consistently across folds.
            benign_mask = (
                (families == "BENIGN") &
                (statuses == "INCLUDE_PRIMARY")
            )

            for position in np.flatnonzero(benign_mask.to_numpy()):
                row_id = manifest.iloc[position]["row_id"]

                if row_id not in benign_assignments:
                    benign_assignments[row_id] = None

            # Assign partitions for new benign rows in this chunk,
            # separately for each capture day.
            new_benign_positions = [
                p for p in np.flatnonzero(benign_mask.to_numpy())
                if benign_assignments[
                    manifest.iloc[p]["row_id"]
                ] is None
            ]

            if new_benign_positions:
                new_assignments = assign_benign_splits(
                    new_benign_positions,
                    rng
                )

                for position, assignment in zip(
                    new_benign_positions,
                    new_assignments
                ):
                    row_id = manifest.iloc[position]["row_id"]
                    benign_assignments[row_id] = assignment

            # Generate one assignment column per LOAO fold.
            for heldout_family in PRIMARY_FAMILIES:
                column = f"fold_{make_slug(heldout_family)}"

                assignments = np.full(
                    len(manifest),
                    "excluded",
                    dtype=object
                )

                primary_mask = statuses == "INCLUDE_PRIMARY"

                known_attack_mask = (
                    primary_mask &
                    (families != "BENIGN") &
                    (families != heldout_family)
                )

                heldout_mask = (
                    primary_mask &
                    (families == heldout_family)
                )

                assignments[known_attack_mask.to_numpy()] = "train"
                assignments[heldout_mask.to_numpy()] = "test"

                for position in np.flatnonzero(benign_mask.to_numpy()):
                    row_id = manifest.iloc[position]["row_id"]
                    assignments[position] = benign_assignments[row_id]

                manifest[column] = assignments

            manifest.to_csv(
                OUTPUT_FILE,
                index=False,
                compression="gzip",
                mode="wt" if first_write else "at",
                header=first_write
            )

            first_write = False
            total_rows += len(chunk)

    print("\n========== GENERATION COMPLETE ==========")
    print(f"Total rows processed: {total_rows:,}")
    print(f"Unique row IDs: {sum(day_offsets.values()):,}")
    print(f"Capture days: {sorted(day_offsets)}")
    print(f"Random seed: {RANDOM_SEED}")
    print(f"LOAO families: {PRIMARY_FAMILIES}")
    print(f"Manifest: {OUTPUT_FILE}")
    print("\nBenign rows assigned:", f"{len(benign_assignments):,}")


if __name__ == "__main__":
    main()
