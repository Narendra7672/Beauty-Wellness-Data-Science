
import pandas as pd
from pathlib import Path

project_path = Path(__file__).resolve().parents[1]

file_path = (
    project_path / "Week-3" /
    "cleaned_2019-Dec_normalized.csv"
)

df = pd.read_csv(file_path)

print("\n--- FINAL DATA VALIDATION ---")

# 1. Dataset dimensions
print("\nDataset shape:")
print(df.shape)

# 2. Missing values
print("\nMissing values:")
print(df.isnull().sum())

# 3. Duplicate records
print("\nDuplicate records:")
print(df.duplicated().sum())

# 4. Min-Max validation
print("\nMin-Max scaling:")
print("Minimum:", df["price_minmax"].min())
print("Maximum:", df["price_minmax"].max())

# 5. Standardization validation
print("\nStandardScaler:")
print("Mean:", df["price_standardized"].mean())
print("Standard deviation:", df["price_standardized"].std())

# 6. Original price preservation
print("\nOriginal price:")
print("Minimum:", df["price"].min())
print("Maximum:", df["price"].max())

# 7. Flagged records
print("\nZero-price records:")
print(df["zero_price_flag"].sum())

print("\nPotential price outliers:")
print(df["price_outlier_flag"].sum())

# 8. Validation status
checks = {
    "No exact duplicate rows": df.duplicated().sum() == 0,
    "Min-Max minimum >= 0": df["price_minmax"].min() >= 0,
    "Min-Max maximum <= 1": df["price_minmax"].max() <= 1,
    "Standardized mean approximately 0":
        abs(df["price_standardized"].mean()) < 0.001,
    "Original price preserved": df["price"].notna().all()
}

print("\n--- VALIDATION CHECKLIST ---")

for check, passed in checks.items():
    print(check, ":", "PASS" if passed else "FAIL")

print("\nValidation completed.")
