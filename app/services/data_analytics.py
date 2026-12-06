import pandas as pd
import numpy as np


def descriptive_statistics(df: pd.DataFrame) -> dict:
    numeric_df = df.select_dtypes(include="number")

    if numeric_df.empty:
        return {}

    stats = numeric_df.describe().T
    stats = stats.rename(columns={"50%": "median"})

    return stats.astype(object).where(
        pd.notna(stats), None
    ).to_dict(orient="index")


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


def group_aggregation(
    df: pd.DataFrame,
    group_column: str,
    value_column: str,
    aggregation: str = "mean"
) -> list[dict]:

    allowed_aggregations = {
        "mean", "median", "sum",
        "min", "max", "count", "std"
    }

    if group_column not in df.columns:
        raise ValueError("Grouping column does not exist.")

    if value_column not in df.columns:
        raise ValueError("Value column does not exist.")

    if aggregation not in allowed_aggregations:
        raise ValueError("Unsupported aggregation method.")

    if not pd.api.types.is_numeric_dtype(df[value_column]):
        raise ValueError("Value column must be numeric.")

    grouped = (
        df.groupby(group_column, dropna=False, observed=True)[value_column]
        .agg(aggregation)
        .reset_index(name="value")
    )

    return grouped.astype(object).where(
        pd.notna(grouped), None
    ).to_dict(orient="records")


def distribution_analysis(
    df: pd.DataFrame,
    bins: int = 10
) -> dict:

    if not isinstance(bins, int) or isinstance(bins, bool):
        raise ValueError("Bins must be an integer.")

    if not 1 <= bins <= 100:
        raise ValueError("Bins must be between 1 and 100.")

    numeric_df = df.select_dtypes(include="number")
    results = {}

    for col in numeric_df.columns:
        values = numeric_df[col].dropna()
        values = values[np.isfinite(values)]

        if values.empty:
            continue

        counts, edges = np.histogram(values, bins=bins)

        skewness = values.skew()
        kurtosis = values.kurt()

        results[str(col)] = {
            "count": int(len(values)),
            "skewness": float(skewness) if pd.notna(skewness) else None,
            "kurtosis": float(kurtosis) if pd.notna(kurtosis) else None,
            "histogram": {
                "counts": counts.tolist(),
                "bin_edges": edges.tolist()
            }
        }

    return results