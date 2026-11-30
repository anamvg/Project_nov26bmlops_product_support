
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the clients dataset
clients = pd.read_csv("data/tabular_data/clients.csv")

# 2. Count clients by SLA tier
sla_counts = clients["sla_tier"].value_counts()

# 3. Define the desired order
tier_order = ["BRONZE", "SILVER", "GOLD", "PLATINUM"]
sla_counts = sla_counts.reindex(tier_order)

# 4. Create the plot
fig, ax = plt.subplots(figsize=(8, 5))

sla_counts.plot(
    kind="bar",
    ax=ax
)

# 5. Add title and labels
ax.set_title("Number of Clients by SLA Tier")
ax.set_xlabel("SLA Tier")
ax.set_ylabel("Number of Clients")
ax.tick_params(axis="x", rotation=0)

# 6. Display values above the bars
for container in ax.containers:
    ax.bar_label(container, padding=3)

# 7. Save the figure
fig.tight_layout()
fig.savefig(
    "reports/figures/clients_by_sla_tier.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print("Client SLA tier plot saved successfully!")


# 8. Count clients by product version
version_counts = clients["product_version"].value_counts()

# 9. Create the plot
fig, ax = plt.subplots(figsize=(8, 5))

version_counts.plot(
    kind="bar",
    ax=ax
)

# 10. Add title and labels
ax.set_title("Number of Clients by Registered Product Version")
ax.set_xlabel("Product Version")
ax.set_ylabel("Number of Clients")
ax.tick_params(axis="x", rotation=0)

# 11. Display values above the bars
for container in ax.containers:
    ax.bar_label(container, padding=3)

# 12. Save the figure
fig.tight_layout()
fig.savefig(
    "reports/figures/clients_by_product_version.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print("Client product version plot saved successfully!")
