import pytest
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)

CSV_DATA = (
    b"department,salary,age\n"
    b"IT,70000,25\n"
    b"Finance,90000,30\n"
    b"IT,80000,27\n"
    b"Marketing,60000,24\n"
)


def dataset_file():
    return {
        "file": ("employees.csv", CSV_DATA, "text/csv")
    }


def test_analyze_dataset():
    response = client.post(
        "/datasets/analyze",
        files=dataset_file()
    )

    assert response.status_code == 200

    analysis = response.json()["analysis"]

    assert analysis["descriptive_statistics"]["salary"]["mean"] == 75000
    assert analysis["descriptive_statistics"]["salary"]["count"] == 4
    assert analysis["categorical_analysis"]["department"]["unique_values"] == 3
    assert "salary" in analysis["correlations"]
    assert "salary" in analysis["outliers"]
    assert "salary" in analysis["distributions"]


def test_aggregate_dataset():
    response = client.post(
        "/datasets/aggregate",
        files=dataset_file(),
        data={
            "group_column": "department",
            "value_column": "salary",
            "aggregation": "mean"
        }
    )

    assert response.status_code == 200

    results = response.json()["results"]

    assert results == [
        {"department": "Finance", "value": 90000},
        {"department": "IT", "value": 75000},
        {"department": "Marketing", "value": 60000}
    ]


def test_aggregate_invalid_column():
    response = client.post(
        "/datasets/aggregate",
        files=dataset_file(),
        data={
            "group_column": "location",
            "value_column": "salary",
            "aggregation": "mean"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Grouping column does not exist."


@pytest.mark.parametrize("chart_type, parameters", [
    ("bar", {
        "x_column": "department",
        "y_column": "salary"
    }),
    ("histogram", {
        "x_column": "salary",
        "bins": 4
    }),
    ("scatter", {
        "x_column": "age",
        "y_column": "salary"
    }),
    ("heatmap", {})
])
def test_visualize_dataset(chart_type, parameters):
    response = client.post(
        "/datasets/visualize",
        files=dataset_file(),
        data={
            "chart_type": chart_type,
            **parameters
        }
    )

    assert response.status_code == 200

    chart = response.json()["chart"]

    assert chart["chart_type"] == chart_type
    assert "data" in chart
    assert "title" in chart


def test_visualize_invalid_chart():
    response = client.post(
        "/datasets/visualize",
        files=dataset_file(),
        data={"chart_type": "invalid"}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Unsupported chart type."


@pytest.mark.parametrize("endpoint, parameters", [
    ("/datasets/analyze", {}),
    ("/datasets/aggregate", {
        "group_column": "department",
        "value_column": "salary"
    }),
    ("/datasets/visualize", {
        "chart_type": "heatmap"
    })
])
def test_empty_dataset(endpoint, parameters):
    response = client.post(
        endpoint,
        files={
            "file": ("empty.csv", b"", "text/csv")
        },
        data=parameters
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "File is empty."