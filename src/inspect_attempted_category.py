
from pathlib import Path
from collections import Counter
import pandas as pd

DATA_DIR = Path("data/raw/CICIDS2017_improved")
CHUNK_SIZE = 100_000

for file_path in sorted(DATA_DIR.glob("*.csv")):
    counts = Counter()

    for chunk in pd.read_csv(
        file_path,
        usecols=["Label", "Attempted Category"],
        chunksize=CHUNK_SIZE,
        low_memory=False
    ):
        for label, attempted in zip(
            chunk["Label"].fillna("<MISSING>").astype(str).str.strip(),
            chunk["Attempted Category"].fillna("<MISSING>").astype(str).str.strip()
        ):
            counts[(label, attempted)] += 1

    print(f"\n{file_path.name}")

    for (label, attempted), count in sorted(counts.items()):
        print(f"{label} | {attempted}: {count:,}")
