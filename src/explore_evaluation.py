import pandas as pd

# 1. Load the evaluation dataset
evaluation = pd.read_csv(
    "data/evaluation_sets/eval_tickets.csv"
)

# 2. Display all evaluation examples
print("\nCOMPLETE EVALUATION DATASET")
print(evaluation.to_string(index=False))

# 3. Inspect dimensions and data types
print("\nDATASET DIMENSIONS")
print(evaluation.shape)

print("\nDATASET INFORMATION")
evaluation.info()

# 4. Check missing values
print("\nMISSING VALUES")
print(evaluation.isnull().sum())

# 5. Count expected ticket categories
print("\nEXPECTED TICKET CATEGORIES")
print(evaluation["expected_category"].value_counts())

# 6. Count expected known issues
print("\nEXPECTED KNOWN ISSUES")
print(evaluation["expected_known_issue"].value_counts(dropna=False))
