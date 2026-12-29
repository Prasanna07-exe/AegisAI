
from pathlib import Path
from collections import Counter
import pandas as pd

DATA_DIR = Path("data/raw/CICIDS2017_improved")
CHUNK_SIZE = 100_000

overall = Counter()

print("\n========== AEGISAI LABEL AUDIT ==========\n")

for file_path in sorted(DATA_DIR.glob("*.csv")):
    counts = Counter()

    for chunk in pd.read_csv(
        file_path,
        chunksize=CHUNK_SIZE,
        low_memory=False
    ):
        label_col = next(
            (c for c in chunk.columns if c.strip().lower() == "label"),
            None
        )

        if label_col is None:
            raise ValueError(f"Label column missing in {file_path.name}")

        labels = chunk[label_col].astype("string").str.strip()
        counts.update(labels.fillna("<MISSING>").value_counts().to_dict())

    overall.update(counts)

    print(f"\n{file_path.name}")
    print(f"Total rows: {sum(counts.values()):,}")

    for label, count in sorted(counts.items()):
        print(f"  {label}: {count:,}")

print("\n========== OVERALL LABEL COUNTS ==========")
for label, count in sorted(overall.items()):
    print(f"{label}: {count:,}")

print(f"\nTotal: {sum(overall.values()):,}")
