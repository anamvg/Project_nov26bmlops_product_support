
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Define paths
data_path = Path("data/tabular_data/product_versions.csv")
output_directory = Path("reports/figures")

# Create the output directory if necessary
output_directory.mkdir(parents=True, exist_ok=True)

# Load data
df = pd.read_csv(data_path)


# 1. Product versions by lifecycle status
status_counts = df["status"].value_counts()

fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(status_counts.index, status_counts.values)

ax.set_title("Product Versions by Lifecycle Status")
ax.set_xlabel("Lifecycle Status")
ax.set_ylabel("Number of Versions")
ax.bar_label(bars, padding=3)

plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(output_directory / "product_versions_by_status.png", dpi=300)
plt.close()


# 2. LTS distribution
lts_counts = df["lts"].map({
    True: "LTS",
    False: "Non-LTS"
}).value_counts()

fig, ax = plt.subplots(figsize=(7, 5))
bars = ax.bar(lts_counts.index, lts_counts.values)

ax.set_title("LTS vs Non-LTS Product Versions")
ax.set_xlabel("Support Classification")
ax.set_ylabel("Number of Versions")
ax.bar_label(bars, padding=3)

plt.tight_layout()
plt.savefig(output_directory / "product_versions_lts.png", dpi=300)
plt.close()


# 3. Breaking changes distribution
breaking_counts = df["breaking_changes"].map({
    True: "Breaking Changes",
    False: "No Breaking Changes"
}).value_counts()

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(breaking_counts.index, breaking_counts.values)

ax.set_title("Product Versions with Breaking Changes")
ax.set_xlabel("Breaking Changes")
ax.set_ylabel("Number of Versions")
ax.bar_label(bars, padding=3)

plt.tight_layout()
plt.savefig(output_directory / "product_versions_breaking_changes.png", dpi=300)
plt.close()

print("Product version plots generated successfully.")
