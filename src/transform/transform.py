from pyspark.sql import SparkSession
from pyspark.sql.functions import col, to_date, when
from pyspark.sql.types import DoubleType, IntegerType


def transform_data(pandas_df, spark=None):
    """Clean order data and calculate revenue using PySpark."""

    if pandas_df.empty:
        raise ValueError("Input dataset is empty")

    if spark is None:
        spark = (
            SparkSession.builder
            .appName("EndToEndETLPipeline")
            .master("local[*]")
            .getOrCreate()
        )

    df = spark.createDataFrame(pandas_df)

    # Convert columns to appropriate data types
    df = (
        df.withColumn("order_id", col("order_id").cast(IntegerType()))
          .withColumn("order_date", to_date(col("order_date"), "yyyy-MM-dd"))
          .withColumn("quantity", col("quantity").cast(IntegerType()))
          .withColumn("unit_price", col("unit_price").cast(DoubleType()))
    )

    # Remove duplicate orders
    df = df.dropDuplicates(["order_id"])

    # Remove records with missing mandatory values
    df = df.dropna(
        subset=["order_id", "order_date", "customer_id",
                "product", "quantity", "unit_price", "status"]
    )

    # Keep valid positive quantities and prices
    df = df.filter(
        (col("quantity") > 0) & (col("unit_price") >= 0)
    )

    # Calculate revenue only for completed orders
    df = df.withColumn(
        "total_amount",
        when(
            col("status") == "completed",
            col("quantity") * col("unit_price")
        ).otherwise(0.0)
    )

    return df


if __name__ == "__main__":
    from src.extract.extract import extract_data

    spark = (
        SparkSession.builder
        .appName("ETLTransformTest")
        .master("local[*]")
        .getOrCreate()
    )

    try:
        raw_data = extract_data()
        transformed_data = transform_data(raw_data, spark)

        transformed_data.show(truncate=False)
        print("Total transformed records:", transformed_data.count())

    finally:
        spark.stop()
