# World Bank Economic Data Pipeline

A containerized data pipeline that fetches GDP per capita data from the World Bank API and loads it into a PostgreSQL database. Built with Docker and Docker Compose.

## Overview

This project demonstrates a simple but complete data engineering pipeline:

- Fetches GDP per capita data for Albania, Greece, Italy, and Denmark (last 12 years)
- Loads the data into a PostgreSQL database
- Fully containerized with Docker Compose for easy reproducibility

## Tech Stack

- **Python 3.11** — data fetching and transformation
- **wbgapi** — official World Bank Python client
- **pandas** — data manipulation
- **SQLAlchemy + psycopg2** — database connectivity
- **PostgreSQL 15** — data storage
- **Docker & Docker Compose** — containerization and orchestration

## Project Structure

```
worldbank-pipeline/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── fetch.py
├── .env              ← not committed (see setup instructions)
└── .gitignore
```

## Getting Started

### Prerequisites

- Docker Desktop installed and running

### Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/worldbank-pipeline.git
   cd worldbank-pipeline
   ```

2. Create a `.env` file in the project root:
   ```
   POSTGRES_USER=admin
   POSTGRES_PASSWORD=secret
   POSTGRES_DB=worldbank
   DATABASE_URL=postgresql://admin:secret@postgres:5432/worldbank
   ```

3. Build and start the pipeline:
   ```bash
   docker compose up -d
   ```

### Verify the data

```bash
docker exec -it worldbank-pipeline-postgres-1 psql -U admin -d worldbank -c "SELECT * FROM gdp_per_capita;"
```

### Shut down

```bash
docker compose down
```

Data is persisted in a Docker volume (`pgdata`) and survives container restarts.

## Updating the Pipeline

After any code changes, rebuild the image:

```bash
docker compose down
docker compose build
docker compose up -d
```

## Data Source

GDP per capita (current USD) — World Bank indicator `NY.GDP.PCAP.CD`  
Countries: Albania (ALB), Greece (GRC), Italy (ITA), Denmark (DNK)  
Source: [World Bank Open Data](https://data.worldbank.org/)
# Docker4DataEngineeringProject
