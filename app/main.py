from fastapi import FastAPI

app = FastAPI(
    title="DataForge",
    description="Privacy-first Agentic AI and Data Intelligence Platform",
    version="0.1.0"
)


@app.get("/")
def root():
    return {"message": "Welcome to DataForge"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}