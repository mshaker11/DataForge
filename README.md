# Agentic AI Research Platform

An agentic AI platform designed to automate document retrieval, research, analysis, and evidence-backed report generation through coordinated AI agents.

## Project Status

Currently in active development.

## Implemented Features

- FastAPI backend
- REST API endpoints
- Server health monitoring endpoint
- Interactive API documentation

## Planned Features

- Multi-agent orchestration using LangGraph
- Retrieval-Augmented Generation (RAG)
- Document ingestion and semantic search
- PostgreSQL and pgvector integration
- Automated AI evaluation and testing
- Docker containerization and cloud deployment

## Technology Stack

### Current
- Python
- FastAPI
- Uvicorn

### Planned
- LangChain
- LangGraph
- Gemini API
- PostgreSQL
- pgvector
- Pandas
- NumPy
- Pytest
- LangSmith
- Docker
- GitHub Actions
- AWS
- Streamlit

## Getting Started

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the backend:

```bash
uvicorn app.main:app --reload
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Application information |
| GET | /health | Server health check |
| GET | /docs | Interactive API documentation |

## License

MIT License

