# API to PostgreSQL ETL Pipeline

A modular ETL pipeline built with **Python**, **PostgreSQL**, and **Docker** that extracts user data from a REST API, flattens nested JSON structures, and performs idempotent upserts into a relational database.

## Architecture

1. **Extract (`extract.py`)**: Fetches raw JSON user data from an external REST API.
2. **Transform (`transform.py`)**: Selects relevant fields and flattens nested dictionaries (address, company).
3. **Load (`load.py`)**: Connects to PostgreSQL via `psycopg2` and performs batch upserts (`ON CONFLICT (id) DO UPDATE`) using parameterized queries (`%s`).
4. **Orchestration (`pipeline.py`)**: Runs the full Extract → Transform → Load workflow in a single command.
5. **Verification (`query.py`)**: Queries the database to verify ingested records.

## Tech Stack

- **Python** (`requests`, `psycopg2-binary`, `python-dotenv`)
- **PostgreSQL** (running in **Docker**)
- **SQL** (Parameterized queries, Upsert / `ON CONFLICT`)

## How to Run

1. **Start PostgreSQL with Docker:**
   ```bash
   docker-compose up -d

   ## Running Unit Tests

Unit tests for the transformation layer are located in `test_transform.py` and run with `pytest`.

With your virtual environment activated, run:

```bash
pytest