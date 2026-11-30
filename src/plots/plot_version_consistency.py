
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the datasets
tickets = pd.read_csv("data/tabular_data/tickets.csv")
clients = pd.read_csv("data/tabular_data/clients.csv")

# 2. Join tickets with customer information
ticket_clients = tickets.merge(
    clients[["client_id", "product_version"]],
    on="client_id",
    how="left",
    suffixes=("_ticket", "_client")
)

# 3. Compare the two product versions
ticket_clients["version_match"] = (
    ticket_clients["product_version_ticket"]
    == ticket_clients["product_version_client"]
)

# 4. Count matching and mismatching versions
consistency_counts = (
    ticket_clients["version_match"]
    .value_counts()
    .reindex([True, False], fill_value=0)
)

consistency_counts.index = [
    "Version matches",
    "Version mismatch"
]

# 5. Create the plot
fig, ax = plt.subplots(figsize=(8, 5))

consistency_counts.plot(
    kind="bar",
    ax=ax
)

# 6. Add title and labels
ax.set_title("Ticket and Customer Product Version Consistency")
ax.set_xlabel("Version Comparison")
ax.set_ylabel("Number of Tickets")
ax.tick_params(axis="x", rotation=0)

# 7. Display values above the bars
for container in ax.containers:
    ax.bar_label(container, padding=3)

# 8. Save the figure
fig.tight_layout()
fig.savefig(
    "reports/figures/ticket_version_consistency.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print("Version consistency plot saved successfully!")
