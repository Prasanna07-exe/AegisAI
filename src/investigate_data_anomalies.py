
from pathlib import Path
import numpy as np
import pandas as pd

DATA_DIR = Path("data/raw/CICIDS2017_improved")
CHUNK_SIZE = 100_000

CHECK_FEATURES = [
    "Fwd URG Flags",
    "Bwd URG Flags",
    "URG Flag Count"
]

RATE_FEATURES = [
    "Flow Bytes/s",
    "Flow Packets/s"
]


def inspect_thursday():
    path = DATA_DIR / "thursday.csv"

    print("\n========== THURSDAY FLAG ANALYSIS ==========")

    for chunk in pd.read_csv(
        path,
        chunksize=CHUNK_SIZE,
        low_memory=False
    ):
        for column in CHECK_FEATURES:
            values = chunk[column].value_counts(dropna=False)

            # Accumulate counts across chunks
            if column not in totals:
                totals[column] = {}

            for value, count in values.items():
                totals[column][str(value)] = (
                    totals[column].get(str(value), 0) + int(count)
                )


def inspect_infinite_values():
    print("\n========== INFINITE VALUE ANALYSIS ==========")

    for path in sorted(DATA_DIR.glob("*.csv")):
        found = 0

        for chunk in pd.read_csv(
            path,
            chunksize=CHUNK_SIZE,
            low_memory=False
        ):
            mask = np.zeros(len(chunk), dtype=bool)

            for column in RATE_FEATURES:
                mask |= np.isinf(
                    pd.to_numeric(chunk[column], errors="coerce")
                )

            affected = chunk.loc[
                mask,
                ["Label", "Flow Duration"] + RATE_FEATURES
            ]

            if not affected.empty:
                if found == 0:
                    print(f"\n{path.name}")

                print(affected.head(10).to_string(index=False))
                found += len(affected)

        if found:
            print(f"Total affected rows: {found}")


if __name__ == "__main__":
    totals = {}
    inspect_thursday()

    for column, counts in totals.items():
        print(f"\n{column}")
        for value, count in sorted(counts.items()):
            print(f"  {value}: {count:,}")

    inspect_infinite_values()
