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


def correlation_analysis(df: pd.DataFrame) -> dict:
    numeric_df = df.select_dtypes(include="number")

    if numeric_df.shape[1] < 2:
        return {}

    correlations = numeric_df.corr(method="pearson")

    return correlations.astype(object).where(
        pd.notna(correlations), None
    ).to_dict(orient="index")


def detect_outliers(df: pd.DataFrame) -> dict:
    numeric_df = df.select_dtypes(include="number")
    results = {}

    for col in numeric_df.columns:
        values = numeric_df[col].dropna()

        if len(values) < 4:
            continue

        q1 = values.quantile(0.25)
        q3 = values.quantile(0.75)
        iqr = q3 - q1

        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr

        outliers = values[
            (values < lower_bound) |
            (values > upper_bound)
        ]

        results[str(col)] = {
            "lower_bound": float(lower_bound),
            "upper_bound": float(upper_bound),
            "outlier_count": int(len(outliers)),
            "outlier_percentage": float(
                len(outliers) / len(values) * 100
            ),
            "outlier_indices": outliers.index.tolist()
        }

    return results