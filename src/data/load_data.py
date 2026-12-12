
from pathlib import Path

import pandas as pd


# Locate the project root directory.
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Locate the directory containing the CSV datasets.
DATA_DIR = PROJECT_ROOT / "data" / "tabular_data"


def load_csv(filename: str) -> pd.DataFrame:
    """
    Load a CSV file from the project's tabular data directory.

    Parameters
    ----------
    filename : str
        Name of the CSV file.

    Returns
    -------
    pd.DataFrame
        Dataset loaded as a pandas DataFrame.
    """
    file_path = DATA_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    return pd.read_csv(file_path)


def load_all_datasets() -> dict[str, pd.DataFrame]:
    """
    Load all structured datasets used by the project.
    """
    datasets = {
        "tickets": load_csv("tickets.csv"),
        "clients": load_csv("clients.csv"),
        "known_issues": load_csv("known_issues.csv"),
        "product_versions": load_csv("product_versions.csv"),
        "sla_matrix": load_csv("sla_matrix.csv"),
    }

    return datasets
