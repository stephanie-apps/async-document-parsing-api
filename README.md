# Document Processing API 
                          

## Quick Start 

### Prerequisites
* Docker and Docker-Compose installed.

### Running the Service 
1. Clone the repository and navigate to the folder:
   ```bash
   git clone https://github.com/stephanie-apps/agentic-async-document-processing-api
   cd agentic-async-document-processing-api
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

