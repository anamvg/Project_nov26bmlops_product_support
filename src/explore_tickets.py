
import pandas as pd

# Define the location of the tickets dataset
file_path = "data/tabular_data/tickets.csv"

# Read the CSV file
tickets = pd.read_csv(file_path)

# Display the first five rows
print("\nFIRST FIVE TICKETS")
print(tickets.head())

# Display the dimensions of the dataset
print("\nDATASET DIMENSIONS")
print(tickets.shape)

# Display column names and data types
print("\nDATASET INFORMATION")
print(tickets.info())

# Count tickets by severity
print("\nTICKETS BY SEVERITY")
print(tickets["severity"].value_counts())


# Investigate missing values
print("\nMISSING VALUES")
print(tickets.isnull().sum())

# Investigate tickets without a resolution ID
print("\nTICKETS WITHOUT RESOLUTION ID")
print(
    tickets[tickets["resolution_id"].isnull()]
    [["ticket_id", "severity", "status", "category", "resolution_id"]]
)
