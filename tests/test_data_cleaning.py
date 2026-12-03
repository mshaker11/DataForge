import pandas as pd
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.data_cleaning import (
    remove_duplicates,
    handle_missing_values,
    standardize_columns,
    trim_whitespace,
    clean_dataset,
    generate_cleaning_report
)

client = TestClient(app)


def test_remove_duplicates():
    df = pd.DataFrame({"name": ["John", "Mike", "John"]})
    assert len(remove_duplicates(df)) == 2
    assert len(df) == 3


@pytest.mark.parametrize("strategy, expected", [
    ("none", 1),
    ("drop", 0),
    ("mean", 0),
    ("median", 0),
    ("mode", 0)
])
def test_missing_values(strategy, expected):
    df = pd.DataFrame({"salary": [75000, None, 85000]})
    cleaned = handle_missing_values(df, strategy)
    assert cleaned.isnull().sum().sum() == expected


def test_standardize_columns():
    df = pd.DataFrame({" Employee Name ": ["John"]})
    cleaned = standardize_columns(df)
    assert cleaned.columns.tolist() == ["employee_name"]


def test_trim_whitespace():
    df = pd.DataFrame({"department": ["IT", " IT ", "IT "]})
    cleaned = trim_whitespace(df)
    assert cleaned["department"].nunique() == 1


def test_cleaning_pipeline():
    df = pd.DataFrame({
        "name": ["John", "Mike", "John"],
        "salary": [75000, None, 75000]
    })

    cleaned = clean_dataset(
        df,
        duplicates=True,
        missing_strategy="median"
    )

    report = generate_cleaning_report(df, cleaned)

    assert len(cleaned) == 2
    assert report["changes"]["rows_removed"] == 1
    assert report["changes"]["missing_values_reduced"] == 1
    assert len(df) == 3


def test_invalid_strategy():
    df = pd.DataFrame({"salary": [75000, None]})

    with pytest.raises(ValueError):
        handle_missing_values(df, "invalid")


def test_clean_endpoint():
    content = b"name,salary\nJohn,75000\nMike,\nJohn,75000"

    response = client.post(
        "/datasets/clean",
        files={"file": ("test.csv", content)},
        data={
            "duplicates": "true",
            "missing_strategy": "median"
        }
    )

    assert response.status_code == 200
    assert response.json()["report"]["after"]["rows"] == 2
    assert response.json()["report"]["after"]["missing_values"] == 0


def test_export_endpoint():
    content = b"name,salary\nJohn,75000\nJohn,75000"

    response = client.post(
        "/datasets/export",
        files={"file": ("test.csv", content)},
        data={"duplicates": "true"}
    )

    assert response.status_code == 200
    assert "text/csv" in response.headers["content-type"]
    assert len(response.text.splitlines()) == 2