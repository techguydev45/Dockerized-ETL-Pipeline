# Dockerized ETL Pipeline

A containerized Python ETL pipeline that extracts cryptocurrency market data from the [CoinGecko API](https://www.coingecko.com/en/api), transforms it, and loads it into a CSV file.

## Project Structure

```
.
├── etl.py              # ETL Python script (Extract → Transform → Load)
├── requirements.txt    # Python dependencies
├── Dockerfile          # Docker image definition
├── docker-compose.yml  # Docker Compose configuration
└── data/               # Output directory (created at runtime)
```

## Prerequisites

- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/install/)

## Quick Start

### Step 1 — Build the Docker image

```bash
docker build -t crypto-etl .
```

### Step 2 — Run the ETL pipeline

```bash
docker compose up
```

The pipeline writes output to `./data/crypto_market_data.csv`.

### Run once and remove container

```bash
docker compose up --build
```

## ETL Pipeline

| Stage | Description |
|-------|-------------|
| **Extract** | Fetches top 10 cryptocurrencies by market cap from CoinGecko |
| **Transform** | Cleans and structures the data (prices, volumes, 24h change) |
| **Load** | Writes results to `data/crypto_market_data.csv` |

## Output

The CSV includes: timestamp, rank, name, symbol, current price (USD), market cap, volume, and 24h price change.
