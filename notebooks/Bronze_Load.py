

customers_df = spark.read.format("csv") \
    .option("header", True) \
    .option("inferSchema", True) \
    .load("/Volumes/main/etl_project/raw_files_volume/customers.csv")

sales_df = spark.read.format("csv") \
    .option("header", True) \
    .option("inferSchema", True) \
    .load("/Volumes/main/etl_project/raw_files_volume/sales.csv")

display(customers_df)
display(sales_df)

# Write Bronze Tables

customers_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("main.etl_project.bronze_customers")

sales_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("main.etl_project.bronze_sales")

customers_df = spark.read.format("csv") \
    .option("header", True) \
    .option("inferSchema", True) \
    .load("/Volumes/main/etl_project/raw_files_volume/customers.csv")

sales_df = spark.read.format("csv") \
    .option("header", True) \
    .option("inferSchema", True) \
    .load("/Volumes/main/etl_project/raw_files_volume/sales.csv")

display(customers_df)
display(sales_df)

# Write Bronze Tables

customers_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("main.etl_project.bronze_customers")

sales_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("main.etl_project.bronze_sales")