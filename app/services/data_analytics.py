import pandas as pd


def descriptive_statistics(df: pd.DataFrame) -> dict:
    numeric_df = df.select_dtypes(include="number")

    if numeric_df.empty:
        return {}

    stats = numeric_df.describe().T
    stats = stats.rename(columns={"50%": "median"})

    return stats.astype(object).where(
        pd.notna(stats), None
    ).to_dict(orient="index")