from fastapi.testclient import TestClient
from app.main import app
from io import BytesIO
import pandas as pd

client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_csv_upload():
    content = b"name,salary\nJohn,75000\nMike,\nJohn,75000"

    response = client.post(
        "/datasets/upload",
        files={"file": ("test.csv", content, "text/csv")}
    )

    assert response.status_code == 200

    profile = response.json()["profile"]

    assert profile["rows"] == 3
    assert profile["columns"] == 2
    assert profile["missing_values"] == 1
    assert profile["duplicate_rows"] == 1


def test_json_upload():
    content = b'[{"name":"John"},{"name":"Mike"}]'

    response = client.post(
        "/datasets/upload",
        files={"file": ("test.json", content, "application/json")}
    )

    assert response.status_code == 200
    assert response.json()["profile"]["rows"] == 2


def test_excel_upload():
    buffer = BytesIO()

    df = pd.DataFrame({"name": ["John", "Mike"]})
    df.to_excel(buffer, index=False)

    response = client.post(
        "/datasets/upload",
        files={"file": ("test.xlsx", buffer.getvalue())}
    )

    assert response.status_code == 200
    assert response.json()["profile"]["rows"] == 2


def test_unsupported_file():
    response = client.post(
        "/datasets/upload",
        files={"file": ("invalid.txt", b"Invalid content")}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Unsupported or invalid dataset"


def test_empty_file():
    response = client.post(
        "/datasets/upload",
        files={"file": ("empty.csv", b"")}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "File is empty"


def test_oversized_file():
    content = b"a" * (11 * 1024 * 1024)

    response = client.post(
        "/datasets/upload",
        files={"file": ("large.csv", content)}
    )

    assert response.status_code == 413