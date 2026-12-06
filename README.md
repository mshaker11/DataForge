# DataForge

**Raw data. Refined intelligence.**

DataForge is an open-source, privacy-first data intelligence
platform designed to transform raw datasets into actionable
insights through automated analytics, machine learning, and
agentic AI.

## Project Overview

DataForge aims to simplify data analysis by combining
traditional computational tools with intelligent AI agents.
The platform is designed to run locally, prioritizing data
privacy and eliminating recurring API costs.

## Development Status

Currently in active development.

### Implemented Features

- FastAPI backend
- REST API foundation
- Health-check endpoint
- Interactive API documentation
- CSV, Excel, and JSON dataset ingestion
- Automated dataset profiling
- Missing value and duplicate detection
- Column-level data type identification
- File format and size validation
- Automated API integration testing with Pytest
- Configurable data cleaning pipeline
- Duplicate record removal
- Mean, median, and mode imputation
- Column name standardization
- Whitespace normalization
- Before-and-after data cleaning reports
- Cleaned dataset export in CSV format
- 19 automated unit and API integration tests
- Descriptive statistics for numerical columns
- Categorical frequency analysis
- Pearson correlation analysis
- IQR-based outlier detection
- Configurable grouping and aggregation
- Distribution analysis, including skewness and kurtosis
- Histograms
- Scatter plots
- Correlation heatmaps
- Structured chart data for frontend integration


### Planned Features

- CSV, Excel, and JSON dataset ingestion
- Automated data profiling and cleaning
- Statistical analysis and anomaly detection
- Interactive data visualizations
- Natural language data exploration
- Multi-agent AI orchestration
- Automated machine learning and model evaluation
- Downloadable analytical reports
- Local LLM inference

## Technology Stack

| Component | Technology | Status |
|---|---|---|
| Backend | Python, FastAPI | Implemented |
| Data Processing | Pandas, NumPy | Planned |
| Machine Learning | Scikit-learn | Planned |
| AI Integration | Ollama, LangChain | Planned |
| Agent Orchestration | LangGraph | Planned |
| Database | PostgreSQL | Planned |
| Visualization | Plotly | Planned |
| Frontend | React, TypeScript | Planned |
| Testing | Pytest | Planned |
| Containerization | Docker | Planned |
| CI/CD | GitHub Actions | Planned |

## Getting Started

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the backend:

```bash
uvicorn app.main:app --reload
```

Access the API documentation at:

http://127.0.0.1:8000/docs

## Development Roadmap

- [x] Project foundation
- [x] Data ingestion
- [x] Data cleaning
- [x] Data cleaning
- [x] Data cleaning
- [x] Analytics and visualization
- [ ] Local LLM integration
- [ ] Agent orchestration
- [ ] Machine learning
- [ ] Database integration
- [ ] Frontend development
- [ ] Testing and deployment
- [ ] Product release

## License

MIT License

## Testing

Run the automated test suite:

```bash
python -m pytest -v
```

The test suite validates dataset ingestion, profiling,
file validation, error handling, and API health.
