from fastapi import FastAPI, UploadFile, File, HTTPException, Form
from fastapi.responses import Response
from app.services.data_ingestion import load_dataset, profile_dataset

from app.services.data_cleaning import (
    clean_dataset,
    generate_cleaning_report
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
        