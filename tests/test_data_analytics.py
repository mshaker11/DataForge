import pandas as pd
import pytest

from app.services.data_analytics import (
    descriptive_statistics,
    categorical_analysis,
    correlation_analysis,
    detect_outliers,
    group_aggregation,
    distribution_analysis
)


def test_descriptive_statistics():
    df = pd.DataFrame({"salary": [10, 20, 30, 40, 50]})

    result = descriptive_statistics(df)

    assert result["salary"]["count"] == 5
    assert result["salary"]["mean"] == 30
    assert result["salary"]["median"] == 30
    assert result["salary"]["min"] == 10
    assert result["salary"]["max"] == 50


def test_descriptive_statistics_no_numeric():
    df = pd.DataFrame({"department": ["IT", "Finance"]})

    assert descriptive_statistics(df) == {}


def test_descriptive_statistics_missing_values():
    df = pd.DataFrame({"salary": [10, None, 30]})

    result = descriptive_statistics(df)

    assert result["salary"]["count"] == 2
    assert result["salary"]["mean"] == 20


def test_categorical_analysis():
    df = pd.DataFrame({
        "department": ["IT", "Finance", "IT", None]
    })

    result = categorical_analysis(df)["department"]

    assert result["unique_values"] == 2
    assert result["missing_values"] == 1
    assert result["most_frequent"] == "IT"
    assert result["value_counts"] == {"IT": 2, "Finance": 1}


def test_correlation_analysis():
    df = pd.DataFrame({
        "x": [1, 2, 3],
        "y": [6, 4, 2]
    })

    result = correlation_analysis(df)

    assert result["x"]["y"] == pytest.approx(-1.0)


def test_correlation_constant_column():
    df = pd.DataFrame({
        "x": [1, 2, 3],
        "y": [5, 5, 5]
    })

    result = correlation_analysis(df)

    assert result["x"]["y"] is None


def test_detect_outliers():
    df = pd.DataFrame({
        "salary": [10, 12, 14, 16, 100]
    })

    result = detect_outliers(df)["salary"]

    assert result["lower_bound"] == 6
    assert result["upper_bound"] == 22
    assert result["outlier_count"] == 1
    assert result["outlier_indices"] == [4]
    assert result["outlier_percentage"] == 20


def test_outliers_insufficient_values():
    df = pd.DataFrame({"salary": [10, 20, 30]})

    assert detect_outliers(df) == {}


@pytest.mark.parametrize("aggregation, expected", [
    ("mean", 20),
    ("median", 20),
    ("sum", 60),
    ("min", 10),
    ("max", 30),
    ("count", 3),
    ("std", 10)
])
def test_group_aggregation(aggregation, expected):
    df = pd.DataFrame({
        "department": ["IT", "IT", "IT"],
        "salary": [10, 20, 30]
    })

    result = group_aggregation(
        df, "department", "salary", aggregation
    )

    assert result[0]["value"] == pytest.approx(expected)


def test_group_aggregation_invalid_column():
    df = pd.DataFrame({"salary": [10, 20, 30]})

    with pytest.raises(ValueError):
        group_aggregation(df, "department", "salary")


def test_distribution_analysis():
    df = pd.DataFrame({
        "salary": [10, 20, 30, 40, 50]
    })

    result = distribution_analysis(df, bins=5)["salary"]

    assert result["count"] == 5
    assert result["skewness"] == pytest.approx(0)
    assert result["histogram"]["counts"] == [1, 1, 1, 1, 1]
    assert len(result["histogram"]["bin_edges"]) == 6


def test_distribution_non_finite_values():
    df = pd.DataFrame({
        "salary": [10, 20, 30, None, float("inf")]
    })

    result = distribution_analysis(df, bins=3)["salary"]

    assert result["count"] == 3
    assert result["kurtosis"] is None


@pytest.mark.parametrize("bins", [0, -1, 101, 2.5, True])
def test_distribution_invalid_bins(bins):
    df = pd.DataFrame({"salary": [10, 20, 30]})

    with pytest.raises(ValueError):
        distribution_analysis(df, bins)