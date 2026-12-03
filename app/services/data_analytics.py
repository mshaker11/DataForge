import pandas as pd


def descriptive_statistics(df: pd.DataFrame) -> dict:
    numeric_df = df.select_dtypes(include="number")
def categorical_analysis(df: pd.DataFrame) -> dict:
    categorical_df = df.select_dtypes(
        include=["object", "string", "category", "bool"]
    )

    results = {}

    for col in categorical_df.columns:
        counts = categorical_df[col].value_counts()

        results[str(col)] = {
            "unique_values": int(categorical_df[col].nunique()),
            "missing_values": int(categorical_df[col].isna().sum()),
            "most_frequent": str(counts.index[0]) if not counts.empty else None,
            "value_counts": {
                str(value): int(count)
                for value, count in counts.head(10).items()
            }
        }

    return results
    if numeric_df.empty:
        return {}

    stats = numeric_df.describe().T
    stats = stats.rename(columns={"50%": "median"})

    return stats.astype(object).where(
        pd.notna(stats), None
    ).to_dict(orient="index")