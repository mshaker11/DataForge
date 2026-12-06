import pandas as pd
import pytest

from app.services.data_visualization import (
    generate_bar_chart,
    generate_histogram,
    generate_scatter_plot,
    generate_correlation_heatmap
)


def test_bar_chart():
    df = pd.DataFrame({
        "department": ["IT", "Finance", "IT"],
        "salary": [70000, 60000, 90000]
    })

    result = generate_bar_chart(df, "department", "salary")

    assert result["chart_type"] == "bar"
    assert result["data"]["x"] == ["Finance", "IT"]
    assert result["data"]["y"] == [60000, 80000]


def test_histogram():
    df = pd.DataFrame({"salary": [10, 20, 30, 40, 50]})

    result = generate_histogram(df, "salary", bins=5)

    assert result["chart_type"] == "histogram"
    assert sum(result["data"]["counts"]) == 5
    assert len(result["data"]["bin_edges"]) == 6


def test_scatter_plot():
    df = pd.DataFrame({
        "age": [20, 30, 40],
        "salary": [40000, 60000, 80000]
    })

    result = generate_scatter_plot(df, "age", "salary")

    assert result["chart_type"] == "scatter"
    assert result["data"]["x"] == [20, 30, 40]
    assert result["data"]["y"] == [40000, 60000, 80000]


def test_scatter_missing_values():
    df = pd.DataFrame({
        "age": [20, None, 40],
        "salary": [40000, 60000, 80000]
    })

    result = generate_scatter_plot(df, "age", "salary")

    assert result["data"]["x"] == [20, 40]
    assert result["data"]["y"] == [40000, 80000]


def test_correlation_heatmap():
    df = pd.DataFrame({
        "x": [1, 2, 3],
        "y": [2, 4, 6]
    })

    result = generate_correlation_heatmap(df)

    assert result["chart_type"] == "heatmap"
    assert result["data"]["x"] == ["x", "y"]
    assert result["data"]["y"] == ["x", "y"]
    assert result["data"]["z"][0][1] == pytest.approx(1.0)


def test_histogram_invalid_column():
    df = pd.DataFrame({"salary": [10, 20, 30]})

    with pytest.raises(ValueError):
        generate_histogram(df, "age")


def test_scatter_non_numeric_column():
    df = pd.DataFrame({
        "department": ["IT", "Finance"],
        "salary": [40000, 60000]
    })

    with pytest.raises(ValueError):
        generate_scatter_plot(df, "department", "salary")


def test_heatmap_insufficient_columns():
    df = pd.DataFrame({"salary": [10, 20, 30]})

    with pytest.raises(ValueError):
        generate_correlation_heatmap(df)


def test_heatmap_constant_column():
    df = pd.DataFrame({
        "x": [1, 2, 3],
        "y": [5, 5, 5]
    })

    result = generate_correlation_heatmap(df)

    assert result["data"]["z"][0][1] is None
    assert result["data"]["z"][1][1] is None