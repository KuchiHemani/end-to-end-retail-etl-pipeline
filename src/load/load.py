import logging
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_PATH = PROJECT_ROOT / "output" / "processed_orders.csv"


def load_data(df, output_path=OUTPUT_PATH):
    """Save transformed order data to a CSV file."""

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    pandas_df = df.toPandas()
    pandas_df.to_csv(output_path, index=False)

    logging.info("Successfully loaded %s records", len(pandas_df))
    print(f"Data successfully saved to: {output_path}")
    print(f"Total records loaded: {len(pandas_df)}")


if __name__ == "__main__":
    from pyspark.sql import SparkSession
    from src.extract.extract import extract_data
    from src.transform.transform import transform_data

    spark = (
        SparkSession.builder
        .appName("ETLLoadTest")
        .master("local[1]")
        .config("spark.pyspark.python", str(PROJECT_ROOT / "venv" / "Scripts" / "python.exe"))
        .getOrCreate()
    )

    try:
        raw_data = extract_data()
        transformed_data = transform_data(raw_data, spark)
        load_data(transformed_data)
    finally:
        spark.stop()
