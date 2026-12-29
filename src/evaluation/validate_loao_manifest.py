
from pathlib import Path
import pandas as pd

MANIFEST = Path("results/manifests/loao_split_manifest.csv.gz")

FOLDS = {
    "DDoS": "fold_ddos",
    "DoS": "fold_dos",
    "Port Scan": "fold_port_scan",
    "Brute Force": "fold_brute_force",
}


def main():
    df = pd.read_csv(MANIFEST, compression="gzip")

    print("\n========== MANIFEST VALIDATION ==========")
    print("Total rows:", f"{len(df):,}")
    print("Unique row IDs:", f"{df['row_id'].nunique():,}")
    print("Duplicate row IDs:", df["row_id"].duplicated().sum())

    assert len(df) == 2_099_976
    assert df["row_id"].nunique() == len(df)

    for family, column in FOLDS.items():
        print(f"\n--- Held-out family: {family} ---")

        counts = df[column].value_counts()
        print(counts.to_string())

        heldout = (
            (df["attack_family"] == family) &
            (df["evaluation_status"] == "INCLUDE_PRIMARY")
        )
        assert (df.loc[heldout, column] == "test").all()

        excluded = df["evaluation_status"] != "INCLUDE_PRIMARY"
        assert (df.loc[excluded, column] == "excluded").all()

        benign = df["attack_family"] == "BENIGN"
        benign_counts = df.loc[benign, column].value_counts()

        assert set(benign_counts.index) == {
            "train", "validation", "test"
        }

        known_attacks = (
            (df["evaluation_status"] == "INCLUDE_PRIMARY") &
            (df["attack_family"] != "BENIGN") &
            (df["attack_family"] != family)
        )

        assert (df.loc[known_attacks, column] == "train").all()

        print("Held-out family leakage: NONE")
        print("Excluded record leakage: NONE")
        print("Known attack partitioning: TRAIN ONLY")
        print("Benign partitioning:")
        print(benign_counts.to_string())

    print("\nALL VALIDATION CHECKS PASSED")


if __name__ == "__main__":
    main()
