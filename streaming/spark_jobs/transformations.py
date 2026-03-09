from pyspark.sql.functions import col


def clean_sales_data(df):

    df = df.withColumn(
        "revenue",
        col("quantity") * col("unit_price")
    )

    df = df.filter(col("quantity") > 0)

    return df