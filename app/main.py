from fastapi import FastAPI, UploadFile, File, HTTPException, Form
from fastapi.responses import Response
from app.services.data_ingestion import load_dataset, profile_dataset

from app.services.data_cleaning import (
    clean_dataset,
    generate_cleaning_report
)

from app.services.data_analytics import (
    descriptive_statistics,
    categorical_analysis,
    correlation_analysis,
    detect_outliers,
    distribution_analysis,
    group_aggregation
)

from app.services.data_visualization import (
    generate_bar_chart,
    generate_histogram,
    generate_scatter_plot,
    generate_correlation_heatmap
)
app = FastAPI(
    title="DataForge",
    description="Privacy-first Agentic AI and Data Intelligence Platform",
    version="0.1.0"
)

MAX_FILE_SIZE = 10 * 1024 * 1024


@app.get("/")
def root():
    return {"message": "Welcome to DataForge"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/datasets/upload")
def upload_dataset(file: UploadFile = File(...)):
    try:
        content = file.file.read(MAX_FILE_SIZE + 1)

        if not content:
            raise HTTPException(
                status_code=400,
                detail="File is empty"
            )

        if len(content) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="File exceeds the 10 MB limit"
            )

        df = load_dataset(file.filename or "", content)
        profile = profile_dataset(df)

        return {
            "filename": file.filename,
            "status": "success",
            "profile": profile
        }

    except HTTPException:
        raise

    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Unsupported or invalid dataset"
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to process dataset"
        )

    finally:
        file.file.close()

@app.post("/datasets/clean")
def clean_uploaded_dataset(
    file: UploadFile = File(...),
    duplicates: bool = Form(False),
    missing_strategy: str = Form("none"),
    standardize: bool = Form(False),
    whitespace: bool = Form(False)
):
    try:
        content = file.file.read(MAX_FILE_SIZE + 1)

        if not content:
            raise HTTPException(400, "File is empty")

        if len(content) > MAX_FILE_SIZE:
            raise HTTPException(413, "File exceeds the 10 MB limit")

        original = load_dataset(file.filename or "", content)

        cleaned = clean_dataset(
            original,
            duplicates=duplicates,
            missing_strategy=missing_strategy,
            standardize=standardize,
            whitespace=whitespace
        )

        report = generate_cleaning_report(original, cleaned)

        return {
            "filename": file.filename,
            "status": "success",
            "report": report
        }

    except HTTPException:
        raise

    except ValueError as e:
        raise HTTPException(400, str(e))

    except Exception:
        raise HTTPException(500, "Unable to clean dataset")

    finally:
        file.file.close()

@app.post("/datasets/export")
def export_dataset(
    file: UploadFile = File(...),
    duplicates: bool = Form(False),
    missing_strategy: str = Form("none"),
    standardize: bool = Form(False),
    whitespace: bool = Form(False)
):
    try:
        content = file.file.read(MAX_FILE_SIZE + 1)

        if not content:
            raise HTTPException(400, "File is empty")

        if len(content) > MAX_FILE_SIZE:
            raise HTTPException(413, "File exceeds the 10 MB limit")

        original = load_dataset(file.filename or "", content)

        cleaned = clean_dataset(
            original,
            duplicates=duplicates,
            missing_strategy=missing_strategy,
            standardize=standardize,
            whitespace=whitespace
        )

        csv_content = cleaned.to_csv(index=False)

        return Response(
            content=csv_content,
            media_type="text/csv",
            headers={
                "Content-Disposition": "attachment; filename=cleaned_dataset.csv"
            }
        )

    except HTTPException:
        raise

    except ValueError as e:
        raise HTTPException(400, str(e))

    except Exception:
        raise HTTPException(500, "Unable to export dataset")

    finally:
        file.file.close()

@app.post("/datasets/analyze")
async def analyze_dataset(file: UploadFile = File(...)):

    content = await file.read(10 * 1024 * 1024 + 1)

    if not content:
        raise HTTPException(
            status_code=400,
            detail="File is empty."
        )

    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="File exceeds the 10 MB limit."
        )

    try:
        df = load_dataset(file.filename, content)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    return {
        "filename": file.filename,
        "analysis": {
            "descriptive_statistics": descriptive_statistics(df),
            "categorical_analysis": categorical_analysis(df),
            "correlations": correlation_analysis(df),
            "outliers": detect_outliers(df),
            "distributions": distribution_analysis(df)
        }
    }
@app.post("/datasets/aggregate")
async def aggregate_dataset(
    file: UploadFile = File(...),
    group_column: str = Form(...),
    value_column: str = Form(...),
    aggregation: str = Form("mean")
):
    content = await file.read(10 * 1024 * 1024 + 1)

    if not content:
        raise HTTPException(
            status_code=400,
            detail="File is empty."
        )

    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="File exceeds the 10 MB limit."
        )

    try:
        df = load_dataset(file.filename, content)

        results = group_aggregation(
            df,
            group_column,
            value_column,
            aggregation
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    return {
        "filename": file.filename,
        "group_column": group_column,
        "value_column": value_column,
        "aggregation": aggregation,
        "results": results
    }
@app.post("/datasets/visualize")
async def visualize_dataset(
    file: UploadFile = File(...),
    chart_type: str = Form(...),
    x_column: str = Form(""),
    y_column: str = Form(""),
    aggregation: str = Form("mean"),
    bins: int = Form(10)
):
    content = await file.read(10 * 1024 * 1024 + 1)

    if not content:
        raise HTTPException(
            status_code=400,
            detail="File is empty."
        )

    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="File exceeds the 10 MB limit."
        )

    try:
        df = load_dataset(file.filename, content)

        if chart_type == "bar":
            chart = generate_bar_chart(
                df, x_column, y_column, aggregation
            )

        elif chart_type == "histogram":
            chart = generate_histogram(
                df, x_column, bins
            )

        elif chart_type == "scatter":
            chart = generate_scatter_plot(
                df, x_column, y_column
            )

        elif chart_type == "heatmap":
            chart = generate_correlation_heatmap(df)

        else:
            raise ValueError("Unsupported chart type.")

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    return {
        "filename": file.filename,
        "chart": chart
    }