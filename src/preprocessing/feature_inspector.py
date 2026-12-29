
import pandas as pd


LABEL_CANDIDATES = [
    "Label",
    "label",
    "Class",
    "class",
    "Category",
    "category",
    "Attack"
]


def detect_label_column(df: pd.DataFrame):
    for column in LABEL_CANDIDATES:
        if column in df.columns:
            return column

    return None


def inspect_features(df: pd.DataFrame, label_column=None) -> dict:
    if label_column is not None and label_column not in df.columns:
        raise ValueError(f"Label column '{label_column}' not found.")

    feature_df = df.drop(columns=[label_column]) if label_column else df

    numeric = feature_df.select_dtypes(include="number")
    categorical = feature_df.select_dtypes(exclude="number")

    result = {
        "numeric_features": list(numeric.columns),
        "categorical_features": list(categorical.columns),
        "constant_features": [
            str(column)
            for column in feature_df.columns
            if feature_df[column].nunique(dropna=False) <= 1
        ],
        "high_cardinality_features": [
            str(column)
            for column in categorical.columns
            if feature_df[column].nunique(dropna=True) > 100
        ]
    }

    if label_column:
        result["label_column"] = label_column
        result["class_distribution"] = {
            str(label): int(count)
            for label, count in (
                df[label_column].value_counts(dropna=False).items()
            )
        }

    return result
