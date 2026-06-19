from pyspark.sql.functions import sum

silver_customers_df = spark.table(
    "main.etl_project.silver_customers"
)

bronze_sales_df = spark.table(
    "main.etl_project.bronze_sales"
)

gold_df = silver_customers_df.join(
    bronze_sales_df,
    "customer_id",
    "inner"
)

gold_country_sales_df = gold_df.groupBy("country") \
    .agg(sum("amount").alias("total_sales"))

display(gold_country_sales_df)

gold_country_sales_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("main.etl_project.gold_country_sales")