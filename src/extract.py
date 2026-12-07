
import pandas as pd
from pathlib import Path


def extract_data():
    file_path = Path("data/raw/orders.csv")

    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    df = pd.read_csv(file_path)

    print("Data extraction completed!")
    print(f"Total records: {len(df)}")

    return df
