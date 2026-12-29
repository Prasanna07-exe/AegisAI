
import numpy as np
import pandas as pd


def validate_dataset(df: pd.DataFrame) -> dict:
    numeric_df = df.select_dtypes(include=np.number)

    missing_values = df.isnull().sum()
    duplicate_rows = int(df.duplicated().sum())

    infinite_values = (
        np.isinf(numeric_df).sum()
        if not numeric_df.empty
        else pd.Series(dtype=int)
    )

    return {
        "total_rows": int(df.shape[0]),
        "total_columns": int(df.shape[1]),
        "duplicate_rows": duplicate_rows,
        "missing_values": {
            str(column): int(count)
            for column, count in missing_values.items()
            if count > 0
        },
        "infinite_values": {
            str(column): int(count)
            for column, count in infinite_values.items()
            if count > 0
        },
        "column_types": {
            str(column): str(dtype)
            for column, dtype in df.dtypes.items()
        }
    }
