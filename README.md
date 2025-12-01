Healthcare ETL and Analytics Pipeline

Overview  
This project demonstrates a full end to end data engineering workflow using synthetic healthcare data. It includes data ingestion, cleaning, transformations, a warehouse schema, and analytics outputs such as SQL queries and dashboards.

Features  
- Automated extract, transform, and load processes  
- Scalable folder structure for real world pipelines  
- SQL modeling for a warehouse  
- Exploratory analysis in notebooks  
- Dashboard examples for analytics teams

Tech Stack  
- Python (Pandas, SQLAlchemy)  
- PostgreSQL  
- SQL  
- Power BI  

Project Structure  
See the docs folder for architecture diagrams and decisions.

How to Run  
1. Install dependencies: pip install -r requirements.txt  
2. Place raw data in data/raw  
3. Run extraction scripts in src/extract  
4. Run transformations in src/transform  
5. Load data to the warehouse with src/load

Data  
Synthetic datasets generated via Synthea to mimic realistic clinical and operational data.

Status  
Active and in progress.

Upcoming Work  
- Add dbt style models  
- Add warehouse schema diagram  
- Add dashboard visuals
