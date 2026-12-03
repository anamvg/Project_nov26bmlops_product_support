
import pandas as pd


REQUIRED_COLUMNS = {
    "tickets": [
        "ticket_id",
        "client_id",
        "product_version",
        "title",
        "description",
        "severity",
        "status",
        "category",
    ],
    "clients": [
        "client_id",
        "product_version",
        "sla_tier",
    ],
    "known_issues": [
        "issue_id",
        "affected_versions",
        "component",
        "workaround",
        "fixed_in_version",
        "severity",
    ],
    "product_versions": [
        "version_id",
        "version_name",
        "status",
    ],
    "sla_matrix": [
        "sla_tier",
        "severity",
        "first_response_hours",
        "resolution_target_hours",
        "escalation_hours",
    ],
}


def validate_required_columns(
    datasets: dict[str, pd.DataFrame],
) -> list[str]:
    """Check whether all required columns exist."""

    errors = []

    for dataset_name, required_columns in REQUIRED_COLUMNS.items():

        if dataset_name not in datasets:
            errors.append(
                f"Dataset missing: {dataset_name}"
            )
            continue

        actual_columns = datasets[dataset_name].columns

        missing_columns = [
            column
            for column in required_columns
            if column not in actual_columns
        ]

        if missing_columns:
            errors.append(
                f"{dataset_name}: missing columns {missing_columns}"
            )

    return errors

UNIQUE_COLUMNS = {
    "tickets": ["ticket_id"],
    "clients": ["client_id"],
    "known_issues": ["issue_id"],
    "product_versions": ["version_id", "version_name"],
}


def validate_unique_identifiers(
    datasets: dict[str, pd.DataFrame],
) -> list[str]:
    """Check whether identifiers are unique."""

    errors = []

    for dataset_name, columns in UNIQUE_COLUMNS.items():

        if dataset_name not in datasets:
            errors.append(f"Dataset missing: {dataset_name}")
            continue

        df = datasets[dataset_name]

        for column in columns:

            if column not in df.columns:
                continue

            if df[column].duplicated().any():
                errors.append(
                    f"{dataset_name}: duplicate values in {column}"
                )

    return errors

def validate_references(
    datasets: dict[str, pd.DataFrame],
) -> list[str]:
    """Check whether references between datasets are valid."""

    errors = []

    # Check that every ticket references an existing customer.
    valid_clients = set(datasets["clients"]["client_id"])

    invalid_clients = (
        set(datasets["tickets"]["client_id"]) - valid_clients
    )

    if invalid_clients:
        errors.append(
            f"Tickets reference unknown clients: {invalid_clients}"
        )

    # Check that every customer uses a registered product version.
    valid_versions = set(
        datasets["product_versions"]["version_name"]
    )

    client_versions = set(
        datasets["clients"]["product_version"].dropna()
    )

    invalid_versions = client_versions - valid_versions

    if invalid_versions:
        errors.append(
            f"Clients reference unknown product versions: {invalid_versions}"
        )

    # Check that every ticket uses a registered product version.
    ticket_versions = set(
        datasets["tickets"]["product_version"].dropna()
    )

    invalid_ticket_versions = ticket_versions - valid_versions

    if invalid_ticket_versions:
        errors.append(
            f"Tickets reference unknown product versions: {invalid_ticket_versions}"
        )

    return errors

def detect_version_mismatches(
    datasets: dict[str, pd.DataFrame],
) -> pd.DataFrame:
    """
    Identify tickets whose reported product version
    differs from the customer's registered version.
    """

    tickets = datasets["tickets"]
    clients = datasets["clients"]

    merged = tickets.merge(
        clients[["client_id", "product_version"]],
        on="client_id",
        how="left",
        suffixes=("_ticket", "_client"),
    )

    mismatches = merged[
        merged["product_version_ticket"]
        != merged["product_version_client"]
    ]

    return mismatches[
        [
            "ticket_id",
            "client_id",
            "product_version_ticket",
            "product_version_client",
        ]
    ]

def validate_required_values(
    datasets: dict[str, pd.DataFrame],
) -> list[str]:
    """Check that essential fields contain no missing values."""

    errors = []

    required_values = {
        "tickets": ["ticket_id", "client_id", "title", "description"],
        "clients": ["client_id", "product_version", "sla_tier"],
        "known_issues": ["issue_id", "title", "symptoms"],
        "product_versions": ["version_name"],
    }

    for dataset_name, columns in required_values.items():

        df = datasets[dataset_name]

        for column in columns:

            missing_count = df[column].isna().sum()

            if missing_count > 0:
                errors.append(
                    f"{dataset_name}: {missing_count} missing values in {column}"
                )

    return errors
