
import pandas as pd
from pathlib import Path

# Project directory
project_path = Path(__file__).resolve().parents[1]

# Input and output paths
input_file = project_path / "Dataset" / "2019-Dec.csv"
output_file = project_path / "Week-3" / "cleaned_2019-Dec_sample.csv"
log_file = project_path / "Week-3" / "cleaning_summary.txt"

# Load the same 10,000 records used in our inspection
df = pd.read_csv(input_file, nrows=10000)

original_rows = len(df)

print("Original rows:", original_rows)

# 1. Standardize column names
df.columns = df.columns.str.strip().str.lower()

# 2. Clean text columns
for col in ["event_type", "category_code", "brand"]:
    df[col] = df[col].astype("string").str.strip()

# Standardize event labels
df["event_type"] = df["event_type"].str.lower()

# 3. Convert event_time to datetime
df["event_time"] = pd.to_datetime(
    df["event_time"],
    errors="coerce",
    utc=True
)

# 4. Handle missing descriptive values
df["category_code"] = df["category_code"].fillna("Unknown")
df["brand"] = df["brand"].fillna("Unknown")

# 5. Remove exact duplicate records
duplicates_removed = int(df.duplicated().sum())
df = df.drop_duplicates().copy()

# 6. Flag zero prices instead of deleting them
df["zero_price_flag"] = df["price"].eq(0)

# 7. Detect potential price outliers using IQR
q1 = df["price"].quantile(0.25)
q3 = df["price"].quantile(0.75)

iqr = q3 - q1

lower_limit = q1 - 1.5 * iqr
upper_limit = q3 + 1.5 * iqr

df["price_outlier_flag"] = (
    (df["price"] < lower_limit) |
    (df["price"] > upper_limit)
)

# 8. Save cleaned sample
df.to_csv(output_file, index=False)

# 9. Generate cleaning summary
with open(log_file, "w", encoding="utf-8") as file:
    file.write("WEEK 3 DATA CLEANING SUMMARY\n")
    file.write(f"Original rows: {original_rows}\n")
    file.write(f"Duplicate rows removed: {duplicates_removed}\n")
    file.write(f"Final rows: {len(df)}\n")
    file.write(
        f"Missing brand after cleaning: {df['brand'].isna().sum()}\n"
    )
    file.write(
        f"Missing category after cleaning: {df['category_code'].isna().sum()}\n"
    )
    file.write(
        f"Missing user sessions retained: {df['user_session'].isna().sum()}\n"
    )
    file.write(
        f"Zero-price records flagged: {df['zero_price_flag'].sum()}\n"
    )
    file.write(
        f"Potential price outliers flagged: "
        f"{df['price_outlier_flag'].sum()}\n"
    )
    file.write(f"IQR lower limit: {lower_limit}\n")
    file.write(f"IQR upper limit: {upper_limit}\n")

print("\n--- CLEANING RESULTS ---")
print("Original rows:", original_rows)
print("Duplicates removed:", duplicates_removed)
print("Final rows:", len(df))
print("Missing brands:", df["brand"].isna().sum())
print("Missing categories:", df["category_code"].isna().sum())
print("Missing sessions retained:", df["user_session"].isna().sum())
print("Zero prices flagged:", df["zero_price_flag"].sum())
print("Potential price outliers:", df["price_outlier_flag"].sum())

print("\nCleaned dataset saved:", output_file)
print("Cleaning summary saved:", log_file)
