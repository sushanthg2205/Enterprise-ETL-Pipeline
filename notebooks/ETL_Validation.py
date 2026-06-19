bronze_count = spark.table(
    "main.etl_project.bronze_customers"
).count()

silver_count = spark.table(
    "main.etl_project.silver_customers"
).count()

sales_count = spark.table(
    "main.etl_project.bronze_sales"
).count()

gold_count = spark.table(
    "main.etl_project.gold_country_sales"
).count()

print("Bronze Customers:", bronze_count)
print("Silver Customers:", silver_count)
print("Sales Records:", sales_count)
print("Gold Records:", gold_count)