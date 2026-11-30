
import pandas as pd

# ==================================================
# 1. LOAD THE DATASETS
# ==================================================

tickets = pd.read_csv("data/tabular_data/tickets.csv")
known_issues = pd.read_csv("data/tabular_data/known_issues.csv")
versions = pd.read_csv("data/tabular_data/product_versions.csv")


# ==================================================
# 2. JOIN TICKETS WITH KNOWN ISSUES
# ==================================================

tickets_with_issues = tickets.merge(
    known_issues,
    left_on="resolution_id",
    right_on="issue_id",
    how="left",
    suffixes=("_ticket", "_issue")
)


# ==================================================
# 3. JOIN THE RESULT WITH PRODUCT VERSIONS
# ==================================================

complete_data = tickets_with_issues.merge(
    versions,
    left_on="product_version",
    right_on="version_name",
    how="left",
    suffixes=("", "_version")
)


# ==================================================
# 4. INSPECT THE RESULTING COLUMNS
# ==================================================

print("\nAVAILABLE COLUMNS")
print(complete_data.columns.tolist())


# ==================================================
# 5. DISPLAY SELECTED INFORMATION
# ==================================================

print("\nTICKETS WITH THEIR KNOWN ISSUES AND VERSIONS")

selected_columns = [
    "ticket_id",
    "product_version",
    "severity_ticket",
    "resolution_id",
    "title_issue",
    "workaround",
    "status",
    "status_version"
]

print(
    complete_data[selected_columns]
    .head(10)
    .to_string(index=False)
)


# ==================================================
# 6. CHECK THE RESULTING DATASET DIMENSIONS
# ==================================================

print("\nRESULTING DATASET DIMENSIONS")
print(complete_data.shape)

print("\nTICKETS WITHOUT A MATCHING KNOWN ISSUE")

print(
    complete_data[
        complete_data["issue_id"].isnull()
    ][["ticket_id", "status", "severity_ticket", "category"]]
)
