
import pandas as pd
from pathlib import Path

# Project directory
project_path = Path(__file__).resolve().parents[1]

# Dataset location
file_path = project_path / "Dataset" / "2019-Dec.csv"

# Load 10,000 records
df = pd.read_csv(file_path, nrows=10000)

# 1. Missing value percentage
print("\n--- MISSING VALUE ANALYSIS ---")

missing = pd.DataFrame({
    "Missing_Count": df.isnull().sum(),
    "Missing_Percentage": (df.isnull().mean() * 100).round(2)
})

print(missing)

# 2. Event type distribution
print("\n--- EVENT TYPE DISTRIBUTION ---")
print(df["event_type"].value_counts())

# 3. Duplicate record investigation
print("\n--- DUPLICATE ANALYSIS ---")

duplicates = df[df.duplicated(keep=False)]

print("Duplicate rows:", df.duplicated().sum())
print("\nSample duplicate records:")
print(duplicates.head(10))

# 4. Price investigation
print("\n--- PRICE ANALYSIS ---")

print("Zero prices:", (df["price"] == 0).sum())
print("Negative prices:", (df["price"] < 0).sum())

print("\nHighest 10 prices:")
print(df["price"].nlargest(10))

# 5. Category and brand investigation
print("\n--- CATEGORY ANALYSIS ---")
print(df["category_code"].value_counts(dropna=False).head(10))

print("\n--- BRAND ANALYSIS ---")
print(df["brand"].value_counts(dropna=False).head(10))

# 6. Save missing value report
output_path = project_path / "Week-3" / "missing_value_report.csv"
missing.to_csv(output_path)

print("\nMissing value report saved successfully!")
print(output_path)
