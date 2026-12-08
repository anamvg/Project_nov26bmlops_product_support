
from pathlib import Path

import pandas as pd

# Define the dataset path
data_path = Path("data/tabular_data/product_versions.csv")

# Load the dataset
df = pd.read_csv(data_path)

# 1. Display the first five records
print("\nFIRST FIVE PRODUCT VERSIONS")
print(df.head())

# 2. Dataset dimensions
print("\nDATASET DIMENSIONS")
print(df.shape)

# 3. Dataset information
print("\nDATASET INFORMATION")
df.info()

# 4. Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# 5. Distribution by status
print("\nPRODUCT VERSIONS BY STATUS")
print(df["status"].value_counts())

# 6. LTS distribution
print("\nLTS DISTRIBUTION")
print(df["lts"].value_counts())

# 7. Breaking changes distribution
print("\nBREAKING CHANGES DISTRIBUTION")
print(df["breaking_changes"].value_counts())

# 8. Release dates
print("\nRELEASE DATES")
print(df[["version_name", "release_date", "status"]].sort_values("release_date"))
