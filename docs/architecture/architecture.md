Architecture overview

Purpose  
This project implements a reusable analytics data pipeline using synthetic healthcare data as an example domain. The same structure could be reused for other industries by swapping in different source systems and business rules.

High level flow  
Source CSV files  
→ Extract layer (Python scripts that read raw files and remove duplicates)  
→ Transform layer (standardization, modeling into facts and dimensions)  
→ Load layer (writing modeled tables into a warehouse folder and database)  
→ Analytics (SQL queries and BI dashboards)

Layers  

1. Data sources  
- Input: CSV files for entities such as patients, encounters, conditions, and observations.  
- Origin: open source synthetic data generator to avoid privacy issues.

2. Storage  
- Raw zone: data/raw  
- Processed zone: data/processed  
- Warehouse zone: data/warehouse and a PostgreSQL database (to be added).

3. Processing  
- Extract: src/extract  
    - Ingests all CSVs from data/raw.  
    - Performs basic data quality checks such as duplicate removal.  
- Transform: src/transform  
    - Standardizes column names and data types.  
    - Builds analytics friendly tables such as patients_dim and encounters_fact.  
- Load: src/load  
    - Loads warehouse tables into PostgreSQL using SQLAlchemy and DDL scripts in sql/warehouse.

4. Analytics  
- SQL queries in sql/analytics for metrics such as encounter volume, condition prevalence, and utilization trends.  
- Dashboards in dashboards/ for visualization in tools such as Power BI.

Design goals  
- Industry agnostic: logic and folder structure do not depend on healthcare specific rules.  
- Modular: extract, transform, load, and analytics are clearly separated.  
- Reproducible: the entire pipeline is controlled through code and versioned data.  
- Extensible: new entities and metrics can be added without major refactoring.
