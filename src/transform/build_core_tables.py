import os
import pandas as pd

# Figure out project root
PROJECT_ROOT = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

DATA_PROCESSED_DIR = os.path.join(PROJECT_ROOT, "data", "processed")
DATA_WAREHOUSE_DIR = os.path.join(PROJECT_ROOT, "data", "warehouse")

print("PROJECT_ROOT:", PROJECT_ROOT)
print("DATA_PROCESSED_DIR:", DATA_PROCESSED_DIR)
print("DATA_WAREHOUSE_DIR:", DATA_WAREHOUSE_DIR)


def load_clean_csv(name: str) -> pd.DataFrame:
    path = os.path.join(DATA_PROCESSED_DIR, name)
    if not os.path.exists(path):
        raise FileNotFoundError(f"Expected file not found: {path}")
    df = pd.read_csv(path)
    print(f"Loaded {name}: {len(df):,} rows, {len(df.columns)} columns")
    return df


def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
    )
    return df


def build_patients_dim(patients: pd.DataFrame) -> pd.DataFrame:
    patients = standardize_columns(patients)

    # Keep a focused set of columns that will be useful for analytics
    cols_to_keep = [
        "id",
        "birthdate",
        "deathdate",
        "gender",
        "race",
        "ethnicity",
        "state",
        "zip",
        "county",
    ]
    existing_cols = [c for c in cols_to_keep if c in patients.columns]
    patients_dim = patients[existing_cols].copy()

    patients_dim = patients_dim.rename(columns={"id": "patient_id"})
    return patients_dim


def build_encounters_fact(encounters: pd.DataFrame) -> pd.DataFrame:
    encounters = standardize_columns(encounters)

    cols_to_keep = [
        "id",
        "patient",
        "provider",
        "organization",
        "payer",
        "start",
        "stop",
        "encounterclass",
        "code",
        "description",
        "base_encounter_cost",
        "total_claim_cost",
        "payer_coverage",
    ]
    existing_cols = [c for c in cols_to_keep if c in encounters.columns]
    encounters_fact = encounters[existing_cols].copy()

    encounters_fact = encounters_fact.rename(
        columns={
            "id": "encounter_id",
            "patient": "patient_id",
            "provider": "provider_id",
            "organization": "organization_id",
            "payer": "payer_id",
            "start": "start_datetime",
            "stop": "stop_datetime",
            "encounterclass": "encounter_class",
        }
    )

    # Parse datetimes if present
    for col in ["start_datetime", "stop_datetime"]:
        if col in encounters_fact.columns:
            encounters_fact[col] = pd.to_datetime(encounters_fact[col], errors="coerce")

    return encounters_fact


def build_conditions_fact(conditions: pd.DataFrame) -> pd.DataFrame:
    conditions = standardize_columns(conditions)

    cols_to_keep = [
        "id",
        "patient",
        "encounter",
        "code",
        "description",
        "start",
        "stop",
    ]
    existing_cols = [c for c in cols_to_keep if c in conditions.columns]
    conditions_fact = conditions[existing_cols].copy()

    conditions_fact = conditions_fact.rename(
        columns={
            "id": "condition_id",
            "patient": "patient_id",
            "encounter": "encounter_id",
            "start": "start_datetime",
            "stop": "stop_datetime",
        }
    )

    for col in ["start_datetime", "stop_datetime"]:
        if col in conditions_fact.columns:
            conditions_fact[col] = pd.to_datetime(conditions_fact[col], errors="coerce")

    return conditions_fact


def main():
    os.makedirs(DATA_WAREHOUSE_DIR, exist_ok=True)

    patients_clean = load_clean_csv("patients_clean.csv")
    encounters_clean = load_clean_csv("encounters_clean.csv")
    conditions_clean = load_clean_csv("conditions_clean.csv")

    patients_dim = build_patients_dim(patients_clean)
    encounters_fact = build_encounters_fact(encounters_clean)
    conditions_fact = build_conditions_fact(conditions_clean)

    patients_dim.to_csv(
        os.path.join(DATA_WAREHOUSE_DIR, "patients_dim.csv"), index=False
    )
    print("Saved patients_dim.csv")

    encounters_fact.to_csv(
        os.path.join(DATA_WAREHOUSE_DIR, "encounters_fact.csv"), index=False
    )
    print("Saved encounters_fact.csv")

    conditions_fact.to_csv(
        os.path.join(DATA_WAREHOUSE_DIR, "conditions_fact.csv"), index=False
    )
    print("Saved conditions_fact.csv")

    print("Core warehouse tables built.")


if __name__ == "__main__":
    main()
