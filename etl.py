"""
Crypto ETL Pipeline
Extracts top cryptocurrency market data, transforms it, and loads to CSV.
"""

import csv
import logging
import os
import sys
from datetime import datetime, timezone

import requests

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

API_URL = "https://api.coingecko.com/api/v3/coins/markets"
OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/app/data")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "crypto_market_data.csv")

COLUMNS = [
    "timestamp",
    "rank",
    "name",
    "symbol",
    "current_price_usd",
    "market_cap_usd",
    "total_volume_usd",
    "price_change_24h_pct",
    "market_cap_rank",
]


def extract(per_page: int = 10) -> list[dict]:
    """Extract top cryptocurrencies from CoinGecko API."""
    params = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": per_page,
        "page": 1,
        "sparkline": "false",
    }
    logger.info("Extracting data from CoinGecko API...")
    response = requests.get(API_URL, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()
    logger.info("Extracted %d records", len(data))
    return data


def transform(raw_data: list[dict]) -> list[dict]:
    """Transform raw API response into clean records."""
    timestamp = datetime.now(timezone.utc).isoformat()
    records = []

    for item in raw_data:
        records.append(
            {
                "timestamp": timestamp,
                "rank": item.get("market_cap_rank"),
                "name": item.get("name"),
                "symbol": item.get("symbol", "").upper(),
                "current_price_usd": item.get("current_price"),
                "market_cap_usd": item.get("market_cap"),
                "total_volume_usd": item.get("total_volume"),
                "price_change_24h_pct": item.get("price_change_percentage_24h"),
                "market_cap_rank": item.get("market_cap_rank"),
            }
        )

    logger.info("Transformed %d records", len(records))
    return records


def load(records: list[dict]) -> str:
    """Load transformed records to CSV file."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(records)

    logger.info("Loaded %d records to %s", len(records), OUTPUT_FILE)
    return OUTPUT_FILE


def run_etl() -> None:
    """Run the full ETL pipeline."""
    logger.info("Starting Crypto ETL Pipeline...")
    try:
        raw = extract()
        transformed = transform(raw)
        output_path = load(transformed)
        logger.info("ETL completed successfully. Output: %s", output_path)
    except requests.RequestException as e:
        logger.error("API request failed: %s", e)
        sys.exit(1)
    except OSError as e:
        logger.error("File operation failed: %s", e)
        sys.exit(1)


if __name__ == "__main__":
    run_etl()
