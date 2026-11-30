
import pandas as pd

# 1. Load the known issues dataset
issues = pd.read_csv("data/tabular_data/known_issues.csv")

# 2. Display the first five records
print("\nFIRST FIVE KNOWN ISSUES")
print(issues.head().to_string(index=False))

# 3. Inspect dataset dimensions
print("\nDATASET DIMENSIONS")
print(issues.shape)

# 4. Inspect column names and data types
print("\nDATASET INFORMATION")
issues.info()

# 5. Count missing values
print("\nMISSING VALUES")
print(issues.isnull().sum())

# 6. Count issues by severity
print("\nKNOWN ISSUES BY SEVERITY")
print(issues["severity"].value_counts())

# 7. Count issues by component
print("\nKNOWN ISSUES BY COMPONENT")
print(issues["component"].value_counts())

# 8. Inspect product versions affected
print("\nAFFECTED PRODUCT VERSIONS")
print(issues["affected_versions"].to_string(index=False))
