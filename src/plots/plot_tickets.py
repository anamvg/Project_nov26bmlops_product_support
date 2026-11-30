
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the tickets dataset
tickets = pd.read_csv("data/tabular_data/tickets.csv")

# 2. Count tickets by severity
severity_counts = tickets["severity"].value_counts()

# 3. Create the plot
fig, ax = plt.subplots(figsize=(8, 5))

severity_counts.plot(
    kind="bar",
    ax=ax
)

# 4. Add title and labels
ax.set_title("Number of Tickets by Severity")
ax.set_xlabel("Severity")
ax.set_ylabel("Number of Tickets")
#ax.tick_params(axis="x", rotation=0)
ax.tick_params(axis="x", rotation=35)
plt.setp(ax.get_xticklabels(), ha="right")

# 5. Display values above the bars
for container in ax.containers:
    ax.bar_label(container, padding=3)

# 6. Save the figure
fig.tight_layout()
fig.savefig(
    "reports/figures/tickets_by_severity.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print("Ticket severity plot saved successfully!")


# 7. Count tickets by status
status_counts = tickets["status"].value_counts()

# 8. Create the plot
fig, ax = plt.subplots(figsize=(8, 5))

status_counts.plot(
    kind="bar",
    ax=ax
)

# 9. Add title and labels
ax.set_title("Number of Tickets by Status")
ax.set_xlabel("Ticket Status")
ax.set_ylabel("Number of Tickets")
ax.tick_params(axis="x", rotation=0)

# 10. Display values above the bars
for container in ax.containers:
    ax.bar_label(container, padding=3)

# 11. Save the figure
fig.tight_layout()
fig.savefig(
    "reports/figures/tickets_by_status.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print("Ticket status plot saved successfully!")


# 12. Count tickets by category
category_counts = tickets["category"].value_counts()

# 13. Create the plot
fig, ax = plt.subplots(figsize=(9, 5))

category_counts.plot(
    kind="bar",
    ax=ax
)

# 14. Add title and labels
ax.set_title("Number of Tickets by Category")
ax.set_xlabel("Ticket Category")
ax.set_ylabel("Number of Tickets")
ax.tick_params(axis="x", rotation=0)

# 15. Display values above the bars
for container in ax.containers:
    ax.bar_label(container, padding=3)

# 16. Save the figure
fig.tight_layout()
fig.savefig(
    "reports/figures/tickets_by_category.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print("Ticket category plot saved successfully!")
