import logging
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_DATA_PATH = PROJECT_ROOT / "data" / "orders.csv"


def extract_data(file_path=RAW_DATA_PATH):
    """Read raw order data from a CSV file."""
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    logging.info("Extracting data from %s", file_path)
    df = pd.read_csv(file_path)

    if df.empty:
        raise ValueError("Input dataset is empty")

    logging.info("Successfully extracted %s records", len(df))
    return df


if __name__ == "__main__":
    data = extract_data()
    print(data.head())
    print(f"\nTotal records extracted: {len(data)}")
