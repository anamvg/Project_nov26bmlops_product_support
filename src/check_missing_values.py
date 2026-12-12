
from pathlib import Path

import pandas as pd


# 1. Define the directory containing our datasets
data_directory = Path("data")

# 2. Find all CSV files inside data/ and its subdirectories
csv_files = sorted(data_directory.rglob("*.csv"))

# 3. Check whether CSV files were found
if not csv_files:
    print("No CSV files found.")
else:
    print(f"Found {len(csv_files)} CSV files.")

# 4. Inspect each CSV file
for file_path in csv_files:

    print("\n" + "=" * 65)
    print(f"DATASET: {file_path}")
    print("=" * 65)

    # Load the dataset
    df = pd.read_csv(file_path)

    # Count missing values in each column
    missing_counts = df.isnull().sum()

    # Calculate percentage of missing values in each column
    missing_percentages = df.isnull().mean() * 100

    # Combine both results into a DataFrame
    missing_summary = pd.DataFrame({
        "missing_values": missing_counts,
        "missing_percentage": missing_percentages
    })

    # Keep only columns containing missing values
    missing_summary = missing_summary[
        missing_summary["missing_values"] > 0
    ]

    # Display the results
    if missing_summary.empty:
        print("No missing values found.")
    else:
        print(missing_summary.round(2))
