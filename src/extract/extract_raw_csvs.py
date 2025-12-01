import os
import pandas as pd

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

DATA_RAW_DIR = os.path.join(PROJECT_ROOT, "data", "raw")
DATA_PROCESSED_DIR = os.path.join(PROJECT_ROOT, "data", "processed")

print("PROJECT_ROOT:", PROJECT_ROOT)
print("DATA_RAW_DIR:", DATA_RAW_DIR)

def load_all_raw_csvs():
    all_files = [f for f in os.listdir(DATA_RAW_DIR) if f.endswith(".csv")]
    dataframes = {}

    for filename in all_files:
        path = os.path.join(DATA_RAW_DIR, filename)
        try:
            df = pd.read_csv(path)
            print(f"Loaded {filename}: {len(df):,} rows, {len(df.columns)} columns")
            dataframes[filename.replace(".csv", "")] = df
        except Exception as e:
            print(f"Error loading {filename}: {e}")

    return dataframes

def save_clean_version(name, df):
    save_path = os.path.join(DATA_PROCESSED_DIR, f"{name}_clean.csv")
    df.to_csv(save_path, index=False)
    print(f"Saved cleaned file: {save_path}")

def main():
    os.makedirs(DATA_PROCESSED_DIR, exist_ok=True)

    dataframes = load_all_raw_csvs()

    for name, df in dataframes.items():
        df = df.drop_duplicates()
        save_clean_version(name, df)

    print("Extraction and basic cleaning completed.")

if __name__ == "__main__":
    main()
