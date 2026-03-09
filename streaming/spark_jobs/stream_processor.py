from pyspark.sql.functions import from_json, col
from pyspark.sql.types import StructType, StringType, IntegerType, DoubleType

from utils import create_spark_session
from transformations import clean_sales_data


spark = create_spark_session()


schema = StructType() \
    .add("invoice_no", StringType()) \
    .add("stock_code", StringType()) \
    .add("description", StringType()) \
    .add("quantity", IntegerType()) \
    .add("unit_price", DoubleType()) \
    .add("customer_id", IntegerType()) \
    .add("country", StringType())


kafka_stream = (
    spark.readStream
    .format("kafka")
    .option("kafka.bootstrap.servers", "localhost:9092")
    .option("subscribe", "sales_events")
    .option("startingOffsets", "latest")
    .load()
)


json_data = kafka_stream.selectExpr("CAST(value AS STRING)")


parsed_data = json_data.select(
    from_json(col("value"), schema).alias("data")
).select("data.*")


clean_data = clean_sales_data(parsed_data)


query = (
    clean_data.writeStream
    .format("csv")
    .option("path", "data/processed/")
    .option("checkpointLocation", "data/checkpoints/")
    .outputMode("append")
    .start()
)


query.awaitTermination()