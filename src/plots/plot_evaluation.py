
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# Define project paths
DATA_PATH = Path("data/evaluation_sets/eval_tickets.csv")
OUTPUT_DIR = Path("reports/figures")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load evaluation dataset
df = pd.read_csv(DATA_PATH)


# Plot 1: Expected ticket categories
category_counts = df["expected_category"].value_counts()

fig, ax = plt.subplots(figsize=(9, 5))

category_counts.plot(
    kind="bar",
    ax=ax
)

ax.set_title("Evaluation Cases by Expected Category")
ax.set_xlabel("Expected category")
ax.set_ylabel("Number of cases")
ax.tick_params(axis="x", rotation=0)

plt.tight_layout()
plt.savefig(
    OUTPUT_DIR / "evaluation_by_category.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close()


# Plot 2: Expected known-issue matches
df["known_issue_status"] = df["expected_known_issue"].notna().map({
    True: "Known issue expected",
    False: "No known issue expected"
})

issue_counts = df["known_issue_status"].value_counts()

fig, ax = plt.subplots(figsize=(8, 5))

issue_counts.plot(
    kind="bar",
    ax=ax
)

ax.set_title("Evaluation Cases by Expected Known-Issue Match")
ax.set_xlabel("Expected known-issue status")
ax.set_ylabel("Number of cases")
ax.tick_params(axis="x", rotation=0)

plt.tight_layout()
plt.savefig(
    OUTPUT_DIR / "evaluation_by_known_issue.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close()


print("Evaluation plots generated successfully.")
print(f"Output directory: {OUTPUT_DIR}")
