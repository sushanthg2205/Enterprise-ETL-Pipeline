\# Enterprise ETL Pipeline using Databricks, PySpark \& Delta Lake



\## Project Overview



This project demonstrates an enterprise-grade ETL pipeline built using Databricks, Unity Catalog, PySpark, and Delta Lake.



The pipeline follows the Medallion Architecture:



Source Files → Bronze → Silver → Gold



\## Architecture



Raw CSV Files

&#x20;   ↓

Unity Catalog Volume

&#x20;   ↓

Bronze Layer (Raw Data)

&#x20;   ↓

Silver Layer (Cleaned Data)

&#x20;   ↓

Gold Layer (Business Aggregations)



\## Technologies



\- Databricks

\- PySpark

\- Delta Lake

\- Unity Catalog

\- SQL



\## Data Flow



\### Bronze Layer

\- Ingest raw customer and sales data.

\- Store as Delta tables.



\### Silver Layer

\- Remove invalid records.

\- Handle null values.

\- Add audit columns.

\- Create salary categories.



\### Gold Layer

\- Join customer and sales data.

\- Aggregate sales by country.

\- Create reporting-ready tables.



\## Tables Created



\- bronze\_customers

\- bronze\_sales

\- silver\_customers

\- gold\_country\_sales



\## Screenshots



\### Bronze Layer

!\[Bronze](screenshots/bronze\_customers.png)



\### Silver Layer

!\[Silver](screenshots/silver\_customers.png)



\### Gold Layer

!\[Gold](screenshots/gold\_country\_sales.png)



\### Validation

!\[Validation](screenshots/etl\_validation.png)



\## Key Features



\- Unity Catalog Volumes

\- Delta Lake Storage

\- Medallion Architecture

\- Data Quality Validation

\- Audit Columns

\- Business Aggregations

\- ETL Validation Metrics



\## Resume Highlights



\- Developed enterprise ETL pipelines using Databricks and PySpark.

\- Implemented Bronze-Silver-Gold Medallion Architecture.

\- Built Delta Lake tables with Unity Catalog integration.

\- Performed data cleansing, transformation, and aggregation.

\- Created reporting-ready analytical datasets.

