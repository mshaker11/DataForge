import pandas as pd
from io import BytesIO
from pathlib import Path


def load_dataset(filename: str, content: bytes) -> pd.DataFrame:
    extension = Path(filename).suffix.lower()

    if extension == ".csv":
        return pd.read_csv(BytesIO(content))

    elif extension == ".xlsx":
        return pd.read_excel(BytesIO(content))

    elif extension == ".json":
        return pd.read_json(BytesIO(content))

    else:
        raise ValueError("Unsupported file format")


def profile_dataset(df: pd.DataFrame) -> dict:
    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "column_names": df.columns.astype(str).tolist(),
        "data_types": {
            str(col): str(dtype)
            for col, dtype in df.dtypes.items()
        },
        "missing_values": int(df.isnull().sum().sum()),
        "missing_by_column": {
            str(col): int(count)
            for col, count in df.isnull().sum().items()
        },
        "duplicate_rows": int(df.duplicated().sum())
    }