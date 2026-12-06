import pandas as pd
import numpy as np
from app.services.data_analytics import (
    group_aggregation,
    distribution_analysis,
    correlation_analysis

)


def generate_bar_chart(
    df: pd.DataFrame,
    group_column: str,
    value_column: str,
    aggregation: str = "mean"
) -> dict:

    records = group_aggregation(
        df,
        group_column,
        value_column,
        aggregation
    )

    return {
        "chart_type": "bar",
        "title": f"{aggregation.title()} of {value_column} by {group_column}",
        "x_label": group_column,
        "y_label": f"{aggregation}({value_column})",
        "data": {
            "x": [record[group_column] for record in records],
            "y": [record["value"] for record in records]
        }
    }


def generate_histogram(
    df: pd.DataFrame,
    column: str,
    bins: int = 10
) -> dict:

    if column not in df.columns:
        raise ValueError("Column does not exist.")

    if not pd.api.types.is_numeric_dtype(df[column]):
        raise ValueError("Column must be numeric.")

    distributions = distribution_analysis(df[[column]], bins)

    if column not in distributions:
        raise ValueError("Column contains no valid numerical values.")

    histogram = distributions[column]["histogram"]

    return {
        "chart_type": "histogram",
        "title": f"Distribution of {column}",
        "x_label": column,
        "y_label": "Frequency",
        "data": {
            "bin_edges": histogram["bin_edges"],
            "counts": histogram["counts"]
        }
    }
def generate_scatter_plot(
    df: pd.DataFrame,
    x_column: str,
    y_column: str
) -> dict:

    if x_column not in df.columns or y_column not in df.columns:
        raise ValueError("Selected column does not exist.")

    if x_column == y_column:
        raise ValueError("Select two different columns.")

    for column in [x_column, y_column]:
        if not pd.api.types.is_numeric_dtype(df[column]):
            raise ValueError("Both columns must be numeric.")

    points = df[[x_column, y_column]].dropna()
    points = points[np.isfinite(points).all(axis=1)]

    if points.empty:
        raise ValueError("No valid numerical pairs found.")

    return {
        "chart_type": "scatter",
        "title": f"{y_column} vs {x_column}",
        "x_label": x_column,
        "y_label": y_column,
        "data": {
            "x": points[x_column].tolist(),
            "y": points[y_column].tolist()
        }
    }
def generate_correlation_heatmap(df: pd.DataFrame) -> dict:

    correlations = correlation_analysis(df)

    if not correlations:
        raise ValueError(
            "At least two numerical columns are required."
        )

    columns = list(correlations.keys())

    matrix = [
        [correlations[row][col] for col in columns]
        for row in columns
    ]

    return {
        "chart_type": "heatmap",
        "title": "Correlation Matrix",
        "x_label": "Variables",
        "y_label": "Variables",
        "data": {
            "x": columns,
            "y": columns,
            "z": matrix
        }
    }