# Async Document Parsing API

## Overview
An asynchronous, event-driven document parsing API built as a self-hosted alternative to managed document parsers like LlamaParse. Supports RAG and agentic workflows by converting unstructured PDFs, DOCX files, and scanned images into validated JSON schemas.

## Tech Stack
* **Language:** Python 3.12+
* **API:** FastAPI, Pydantic v2, Uvicorn
* **Data Layer:** PostgreSQL, Alembic, SQLAlchemy v2, Redis, ARQ, RustFS (object storage)
* **LLM & Document Parsers:** LangChain, Groq
* **Observability**: Structlog 
* **DevOps:** Docker, Docker-Compose, GitHub Actions

## Quick Start 

### Prerequisites
* Docker and Docker-Compose installed.
* Active Groq API key.


### Running the Service 
1. Clone the repository and navigate to the folder:
   ```bash
   git clone https://github.com/stephanie-apps/async-document-parsing-api
   cd async-document-parsing-api
   ```

2. Rename the `.env.example` file in the root directory to `.env` and populate with your values
   ```bash
   cp .env.example .env
   ```

3. Start the API and PostgreSQL database:
   ```bash
   docker compose up --build
   ```
   
4. Run migrations
   ```bash
   docker compose exec api uv run alembic upgrade head
   ```


## Usage

#### Interactive API Documentation
* **Swagger UI:** `http://localhost:8000/docs`
* **ReDoc:** `http://localhost:8000/redoc`



## License

This project is licensed under the **GNU Affero General Public License v3.0 (AGPL-3.0)** — see the [LICENSE](LICENSE) file for details.

