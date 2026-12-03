import pandas as pd
from app.services.data_ingestion import profile_dataset

def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    return df.drop_duplicates().reset_index(drop=True)

def handle_missing_values(
    df: pd.DataFrame,
    strategy: str
) -> pd.DataFrame:

    cleaned_df = df.copy()

    if strategy == "none":
        return cleaned_df

    elif strategy == "drop":
        return cleaned_df.dropna().reset_index(drop=True)

    elif strategy in ("mean", "median"):
        numeric_columns = cleaned_df.select_dtypes(
            include="number"
        ).columns

        for col in numeric_columns:
            if strategy == "mean":
                value = cleaned_df[col].mean()
            else:
                value = cleaned_df[col].median()

            if pd.notna(value):
                cleaned_df[col] = (
                    cleaned_df[col].astype("float64").fillna(value)
                )

    elif strategy == "mode":
        for col in cleaned_df.columns:
            mode = cleaned_df[col].mode()

            if not mode.empty:
                cleaned_df[col] = cleaned_df[col].fillna(
                    mode.iloc[0]
                )

    else:
        raise ValueError("Invalid cleaning strategy")

    return cleaned_df

def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    cleaned_df = df.copy()

    cleaned_df.columns = (
        cleaned_df.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(r"[^a-z0-9]+", "_", regex=True)
        .str.strip("_")
    )

    if cleaned_df.columns.duplicated().any():
        raise ValueError("Standardization creates duplicate column names")

    if (cleaned_df.columns == "").any():
        raise ValueError("Standardization creates empty column names")

    return cleaned_df


def trim_whitespace(df: pd.DataFrame) -> pd.DataFrame:
    cleaned_df = df.copy()

    for col in cleaned_df.columns:
        cleaned_df[col] = cleaned_df[col].map(
            lambda value: value.strip()
            if isinstance(value, str)
            else value
        )

    return cleaned_df

def clean_dataset(
    df: pd.DataFrame,
    duplicates: bool = False,
    missing_strategy: str = "none",
    standardize: bool = False,
    whitespace: bool = False
) -> pd.DataFrame:

    cleaned_df = df.copy()

    if standardize:
        cleaned_df = standardize_columns(cleaned_df)

    if whitespace:
        cleaned_df = trim_whitespace(cleaned_df)

    if duplicates:
        cleaned_df = remove_duplicates(cleaned_df)

    cleaned_df = handle_missing_values(
        cleaned_df, missing_strategy
    )

    return cleaned_df

def generate_cleaning_report(
    original: pd.DataFrame,
    cleaned: pd.DataFrame
) -> dict:

    before = profile_dataset(original)
    after = profile_dataset(cleaned)

    return {
        "before": before,
        "after": after,
        "changes": {
            "rows_removed": before["rows"] - after["rows"],
            "missing_values_reduced": (
                before["missing_values"] - after["missing_values"]
            ),
            "duplicate_rows_reduced": (
                before["duplicate_rows"] - after["duplicate_rows"]
            )
        }
    }