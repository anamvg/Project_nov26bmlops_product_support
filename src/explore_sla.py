import pandas as pd

# 1. Load the SLA dataset
sla = pd.read_csv("data/tabular_data/sla_matrix.csv")

# 2. Display the complete dataset
print("\nSLA MATRIX")
print(sla.to_string(index=False))

# 3. Inspect dimensions and data types
print("\nDATASET DIMENSIONS")
print(sla.shape)

print("\nDATASET INFORMATION")
sla.info()

# 4. Check missing values
print("\nMISSING VALUES")
print(sla.isnull().sum())

# 5. Check for duplicate SLA tier / severity combinations
print("\nDUPLICATE SLA COMBINATIONS")
print(
    sla[sla.duplicated(subset=["sla_tier", "severity"], keep=False)]
    .to_string(index=False)
)

# 6. Check the number of severity levels per SLA tier
print("\nSEVERITY LEVELS PER SLA TIER")
print(sla.groupby("sla_tier")["severity"].nunique())
