
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.preprocessing import MinMaxScaler, StandardScaler

# Project directory
project_path = Path(__file__).resolve().parents[1]

# Load cleaned sample
input_file = project_path / "Week-3" / "cleaned_2019-Dec_sample.csv"

df = pd.read_csv(input_file)

# 1. Calculate IQR limits
q1 = df["price"].quantile(0.25)
q3 = df["price"].quantile(0.75)

iqr = q3 - q1

lower_limit = q1 - 1.5 * iqr
upper_limit = q3 + 1.5 * iqr

# 2. Identify potential outliers
outliers = df[
    (df["price"] < lower_limit) |
    (df["price"] > upper_limit)
]

print("\n--- OUTLIER ANALYSIS ---")
print("Q1:", q1)
print("Q3:", q3)
print("IQR:", iqr)
print("Lower limit:", lower_limit)
print("Upper limit:", upper_limit)
print("Potential outliers:", len(outliers))

print("\nOutlier price summary:")
print(outliers["price"].describe())

# 3. Plot price distribution
plt.figure(figsize=(8, 5))
plt.hist(df["price"], bins=50)
plt.title("Product Price Distribution")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# 4. Plot price boxplot
plt.figure(figsize=(8, 4))
plt.boxplot(df["price"])
plt.title("Product Price Boxplot")
plt.ylabel("Price")
plt.tight_layout()
plt.show()

# 5. Normalize price using Min-Max Scaling
minmax_scaler = MinMaxScaler()

df["price_minmax"] = minmax_scaler.fit_transform(
    df[["price"]]
)

# 6. Standardize price using StandardScaler
standard_scaler = StandardScaler()

df["price_standardized"] = standard_scaler.fit_transform(
    df[["price"]]
)

# 7. Save normalized dataset
output_file = (
    project_path / "Week-3" /
    "cleaned_2019-Dec_normalized.csv"
)

df.to_csv(output_file, index=False)

print("\n--- NORMALIZATION RESULTS ---")
print(df[[
    "price",
    "price_minmax",
    "price_standardized"
]].head())

print("\nNormalized dataset saved:")
print(output_file)
