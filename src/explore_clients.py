import pandas as pd

# 1. Load the clients dataset
clients = pd.read_csv("data/tabular_data/clients.csv")

# 2. Inspect the first five customers
print("\nFIRST FIVE CLIENTS")
print(clients.head().to_string(index=False))

# 3. Inspect dimensions and data types
print("\nDATASET DIMENSIONS")
print(clients.shape)

print("\nDATASET INFORMATION")
clients.info()

# 4. Check missing values
print("\nMISSING VALUES")
print(clients.isnull().sum())

# 5. Count customers by SLA tier
print("\nCLIENTS BY SLA TIER")
print(clients["sla_tier"].value_counts())

# 6. Count customers by product version
print("\nCLIENTS BY PRODUCT VERSION")
print(clients["product_version"].value_counts())
