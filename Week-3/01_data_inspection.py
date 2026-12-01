
import pandas as pd
from pathlib import Path

# Find project directory
project_path = Path(__file__).resolve().parents[1]

# Dataset location
file_path = project_path / "Dataset" / "2019-Dec.csv"

# Read a sample of 10,000 rows
df = pd.read_csv(file_path, nrows=10000)

print("\n--- FIRST FIVE RECORDS ---")
print(df.head())

print("\n--- DATASET SHAPE ---")
print(df.shape)

print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

print("\n--- DATA TYPES ---")
print(df.dtypes)

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE ROWS ---")
print(df.duplicated().sum())

print("\n--- STATISTICAL SUMMARY ---")
print(df.describe(include="all"))

