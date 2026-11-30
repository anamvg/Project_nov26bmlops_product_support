import pandas as pd

# 1. Load the datasets
tickets = pd.read_csv("data/tabular_data/tickets.csv")
clients = pd.read_csv("data/tabular_data/clients.csv")

# 2. Join tickets with customer information
tickets_with_clients = tickets.merge(
    clients,
    on="client_id",
    how="left",
    suffixes=("_ticket", "_client"),
    indicator=True
)

# 3. Inspect the resulting dataset
print("\nTICKETS WITH CUSTOMER INFORMATION")
print(
    tickets_with_clients[
        [
            "ticket_id",
            "client_id",
            "company_name",
            "product_version_ticket",
            "product_version_client",
            "sla_tier",
            "_merge"
        ]
    ].to_string(index=False)
)

# 4. Check whether every ticket has a matching customer
print("\nCUSTOMER MATCHING RESULTS")
print(tickets_with_clients["_merge"].value_counts())

# 5. Identify product-version inconsistencies
version_mismatches = tickets_with_clients[
    tickets_with_clients["product_version_ticket"]
    != tickets_with_clients["product_version_client"]
]

print("\nPRODUCT VERSION MISMATCHES")
print(
    version_mismatches[
        [
            "ticket_id",
            "client_id",
            "company_name",
            "product_version_ticket",
            "product_version_client"
        ]
    ].to_string(index=False)
)

# 6. Display the distribution of tickets by SLA tier
print("\nTICKETS BY CUSTOMER SLA TIER")
print(tickets_with_clients["sla_tier"].value_counts())
