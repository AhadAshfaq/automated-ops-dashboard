# Enterprise Energy Operations: ETL Pipeline & BI Dashboard ⚡

An end-to-end data engineering and business intelligence solution designed to extract, transform, and visualize hourly energy consumption data for grid operations.

## 🚀 The Objective
To demonstrate a complete enterprise data workflow: moving raw operational time-series data through a Python-based ETL pipeline into a containerized relational database, and serving it dynamically to a Power BI dashboard for executive decision-making.

## 🛠️ Tech Stack
* **Data Engineering (ETL):** Python, Pandas, SQLAlchemy
* **Database & DevOps:** PostgreSQL, Docker
* **Business Intelligence:** Power BI (DirectQuery)

## 🏗️ Architecture Flow
1. **Extract:** Raw time-series CSV data (Over 120,000+ hourly records) is ingested via Python.
2. **Transform:** Pandas handles missing value imputation (forward-fill), datetime parsing, and feature extraction (Hour, Day of Week, Month).
3. **Load:** The clean dataset is pushed into a local PostgreSQL database running inside an isolated Docker container.
4. **Visualize:** Power BI connects directly to the PostgreSQL database to render interactive KPIs, historical trends, and a peak-usage heatmap.

## 📂 Dataset
The pipeline processes the [Hourly Energy Consumption Dataset](https://www.kaggle.com/datasets/robikscube/hourly-energy-consumption) from Kaggle, representing operational Megawatt (MW) demand over several years.

## 💻 How to Run Locally

1. **Start the PostgreSQL Database via Docker:**
   ```bash
   docker run --name operations-db -e POSTGRES_USER=admin -e POSTGRES_PASSWORD=admin -e POSTGRES_DB=energy_data -p 5433:5432 -d postgres
   ```

2. **Run the ETL Pipeline:**
   ```bash 
    pip install pandas sqlalchemy psycopg2-binary
    python etl_pipeline.py
    ```

3. **Connect Power BI:**
   Open Power BI Desktop, select "Get Data" -> PostgreSQL, and connect to localhost:5433 using the credentials defined in the Docker command.

📊 Final Power BI Dashboard

![Final Dashboard](dashboard_demo.png)
