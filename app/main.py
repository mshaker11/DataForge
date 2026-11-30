from fastapi import FastAPI

app = FastAPI(
    title="Agentic AI Research Platform",
    description="Multi-agent research and document analysis platform",
    version="0.1.0"
)

@app.get("/")
def root():
    return {"message": "Agentic AI Research Platform"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}