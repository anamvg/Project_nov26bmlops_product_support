
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the known issues dataset
issues = pd.read_csv("data/tabular_data/known_issues.csv")

# 2. Count issues by severity
severity_counts = issues["severity"].value_counts()

# 3. Define the severity order
severity_order = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]
severity_counts = severity_counts.reindex(severity_order)

# 4. Create the plot
fig, ax = plt.subplots(figsize=(8, 5))

severity_counts.plot(
    kind="bar",
    ax=ax
)

# 5. Add title and labels
ax.set_title("Number of Known Issues by Severity")
ax.set_xlabel("Severity")
ax.set_ylabel("Number of Known Issues")
ax.tick_params(axis="x", rotation=0)

# 6. Display values above the bars
for container in ax.containers:
    ax.bar_label(container, padding=3)

# 7. Save the figure
fig.tight_layout()
fig.savefig(
    "reports/figures/known_issues_by_severity.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print("Known issues severity plot saved successfully!")


# 8. Count known issues by component
component_counts = issues["component"].value_counts()

# 9. Create the plot
fig, ax = plt.subplots(figsize=(10, 6))

component_counts.plot(
    kind="bar",
    ax=ax
)

# 10. Add title and labels
ax.set_title("Number of Known Issues by Component")
ax.set_xlabel("Technical Component")
ax.set_ylabel("Number of Known Issues")

ax.tick_params(axis="x", rotation=35)
plt.setp(ax.get_xticklabels(), ha="right")

# 11. Display values above the bars
for container in ax.containers:
    ax.bar_label(container, padding=3)

# 12. Save the figure
fig.tight_layout()
fig.savefig(
    "reports/figures/known_issues_by_component.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print("Known issues component plot saved successfully!")
