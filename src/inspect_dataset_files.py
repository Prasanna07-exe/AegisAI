
from pathlib import Path

DATA_DIR = Path("data/raw/CICIDS2017_improved")


def inspect_files():
    if not DATA_DIR.exists():
        print("Dataset directory not found.")
        print(f"Expected location: {DATA_DIR.resolve()}")
        return

    files = sorted(DATA_DIR.rglob("*"))

    print("\n========== AEGISAI DATASET INVENTORY ==========\n")

    for file in files:
        if file.is_file():
            size_mb = file.stat().st_size / (1024 * 1024)

            print(f"File: {file.relative_to(DATA_DIR)}")
            print(f"Size: {size_mb:.2f} MB")
            print("-" * 50)

    print("\nTotal files:", sum(f.is_file() for f in files))


if __name__ == "__main__":
    inspect_files()
