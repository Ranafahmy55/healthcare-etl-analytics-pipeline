# Healthcare ETL and Analytics Pipeline

## Project Overview
This project implements an end to end data pipeline using synthetic healthcare data. It follows a data engineering structure with raw ingestion, transformations, database loading, and analytics. The design is industry agnostic and the same pattern can be applied to finance, retail, operations, or any structured domain.

## Features
- Automated extract step that reads all raw source files
- Transform layer that builds dimensional and fact tables
- Load layer that writes modeled tables into a SQLite warehouse database
- Analytics examples written in SQL and Python
- Clear folder structure modeled after standard data engineering practices
- Jupyter notebook included for exploratory analysis and validation
- Power BI dashboard for visualization

## Tech Stack
- Python (Pandas, SQLAlchemy)
- SQLite
- Jupyter Notebook
- SQL
- Power BI
- Virtual environment for reproducibility

## Project Structure
```
healthcare-etl-analytics-pipeline
    data/
        raw/
        processed/
        warehouse/
    docs/
        architecture/
        screenshots/
    notebooks/
    dashboards/
    src/
        extract/
        transform/
        load/
    README.md
    requirements.txt
```

## How the Pipeline Works

### 1. Extract
Reads all CSV files from the raw folder, performs quality checks, and writes cleaned versions into the processed folder.  
Run:
```
python -m src.extract.extract_raw_csvs
```

### 2. Transform
Standardizes columns and builds warehouse-ready tables including:
- patients_dim
- encounters_fact
- conditions_fact

Saved into the warehouse folder.  
Run:
```
python -m src.transform.build_core_tables
```

### 3. Load
Loads the modeled tables into a SQLite database located at:  
data/warehouse/warehouse.db  
Run:
```
python -m src.load.load_to_sqlite
```

### 4. Analyze
The explore_warehouse.ipynb notebook contains:
- total patient counts
- encounter volume metrics
- encounter distributions
- most common conditions
- encounter class breakdown
- basic cost summaries

## Business Questions Answered
- What conditions are most common across the population
- How many encounters does each patient have
- Which encounter types have the highest volume
- Which conditions appear in different encounter classes
- How many patients, encounters, and conditions exist in the warehouse

## Dashboard
The Power BI dashboard highlights:
- Top 10 conditions by distinct patients
- Encounter class breakdown
- Distribution of encounters per patient

Dashboard file:
dashboards/healthcare_dashboard.pbix

Dashboard preview:
docs/screenshots/dashboard.png

## Data Source
This project uses synthetic datasets from the Synthea generator. These resemble realistic EHR data without containing any real patient information.

## Status
Pipeline is complete and functional. Optional extensions include a PostgreSQL warehouse or additional fact tables.
