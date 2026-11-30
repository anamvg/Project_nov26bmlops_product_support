import pandas as pd

# 1. Load both datasets
issues = pd.read_csv("data/tabular_data/known_issues.csv")
versions = pd.read_csv("data/tabular_data/product_versions.csv")

# 2. Split affected_versions into individual versions
issue_versions = (
    issues.assign(
        affected_version=issues["affected_versions"].str.split("|", regex=False)
    )
    .explode("affected_version")
)

# 3. Display each issue and its affected versions
print("\nKNOWN ISSUES BY AFFECTED VERSION")
print(
    issue_versions[
        ["issue_id", "affected_version", "fixed_in_version"]
    ].to_string(index=False)
)

# 4. Check whether every affected version exists in product_versions.csv
valid_versions = versions["version_name"].tolist()

invalid_affected_versions = issue_versions[
    ~issue_versions["affected_version"].isin(valid_versions)
]

print("\nAFFECTED VERSIONS NOT FOUND IN PRODUCT VERSIONS")
print(invalid_affected_versions.to_string(index=False))

# 5. Check whether every fixed_in_version exists
invalid_fixed_versions = issues[
    ~issues["fixed_in_version"].isin(valid_versions)
]

print("\nFIXED VERSIONS NOT FOUND IN PRODUCT VERSIONS")
print(invalid_fixed_versions.to_string(index=False))
