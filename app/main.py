from fastapi import FastAPI, UploadFile, File, HTTPException

from app.services.data_ingestion import load_dataset, profile_dataset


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