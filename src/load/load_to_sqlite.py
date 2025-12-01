import os
import pandas as pd
from sqlalchemy import create_engine

# Figure out project root: load_to_sqlite.py -> load -> src -> project root
PROJECT_ROOT = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

DATA_WAREHOUSE_DIR = os.path.join(PROJECT_ROOT, "data", "warehouse")
DB_PATH = os.path.join(DATA_WAREHOUSE_DIR, "warehouse.db")

print("PROJECT_ROOT:", PROJECT_ROOT)
print("DATA_WAREHOUSE_DIR:", DATA_WAREHOUSE_DIR)
print("DB_PATH:", DB_PATH)


def load_csv(name: str) -> pd.DataFrame:
    path = os.path.join(DATA_WAREHOUSE_DIR, name)
    if not os.path.exists(path):
        raise FileNotFoundError(f"Expected file not found: {path}")
    df = pd.read_csv(path)
    print(f"Loaded {name}: {len(df):,} rows, {len(df.columns)} columns")
    return df


def main():
    os.makedirs(DATA_WAREHOUSE_DIR, exist_ok=True)

    # SQLite connection string
    engine = create_engine(f"sqlite:///{DB_PATH}")

    # Load warehouse CSVs
    patients_dim = load_csv("patients_dim.csv")
    encounters_fact = load_csv("encounters_fact.csv")
    conditions_fact = load_csv("conditions_fact.csv")

    # Write to database
    patients_dim.to_sql("patients_dim", engine, if_exists="replace", index=False)
    print("Loaded patients_dim into SQLite")

    encounters_fact.to_sql("encounters_fact", engine, if_exists="replace", index=False)
    print("Loaded encounters_fact into SQLite")

    conditions_fact.to_sql("conditions_fact", engine, if_exists="replace", index=False)
    print("Loaded conditions_fact into SQLite")

    print("All core warehouse tables loaded into SQLite database.")


if __name__ == "__main__":
    main()
