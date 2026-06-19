from pyspark.sql.functions import *

bronze_customers_df = spark.table(
    "main.etl_project.bronze_customers"
)

silver_customers_df = bronze_customers_df.filter(
    col("age") > 0
).filter(
    col("email").contains("@")
).withColumn(
    "salary",
    when(col("salary").isNull(), 0)
    .otherwise(col("salary"))
)

silver_customers_df = silver_customers_df \
    .withColumn("created_date", current_timestamp()) \
    .withColumn("created_by", lit("databricks_etl")) \
    .withColumn("updated_date", current_timestamp())

silver_customers_df = silver_customers_df.withColumn(
    "salary_category",
    when(col("salary") >= 9000, "High")
    .when(col("salary") >= 6000, "Medium")
    .otherwise("Low")
)

display(silver_customers_df)

silver_customers_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("main.etl_project.silver_customers")