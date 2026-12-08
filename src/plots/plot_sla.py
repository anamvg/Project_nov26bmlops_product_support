import matplotlib.pyplot as plt
import pandas as pd

# 1. Load the SLA dataset
sla = pd.read_csv("data/tabular_data/sla_matrix.csv")

# 2. Transform the data into a table suitable for plotting
sla_pivot = sla.pivot(
    index="sla_tier",
    columns="severity",
    values="first_response_hours"
)

# 3. Define the desired order
tier_order = ["BRONZE", "SILVER", "GOLD", "PLATINUM"]
severity_order = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]

sla_pivot = sla_pivot.reindex(
    index=tier_order,
    columns=severity_order
)

# 4. Create the plot
fig, ax = plt.subplots(figsize=(10, 6))

sla_pivot.plot(
    kind="bar",
    ax=ax,
    width=0.8
)

# 5. Add titles and labels
ax.set_title(
    "First-Response Targets by SLA Tier",
    fontsize=14
)

ax.set_xlabel("SLA Tier")
ax.set_ylabel("First-Response Time (hours)")

ax.legend(title="Severity")

ax.tick_params(axis="x", rotation=0)

# 6. Display labels only for defined SLA targets
for container, severity in zip(
    ax.containers,
    sla_pivot.columns,
    strict=True
):
    labels = [
        f"{value:.1f}" if pd.notna(value) else ""
        for value in sla_pivot[severity]
    ]

    ax.bar_label(
        container,
        labels=labels,
        padding=3
    )
# 7. Improve layout and save
fig.tight_layout()

fig.savefig(
    "reports/figures/first_response_targets.png",
    dpi=300,
    bbox_inches="tight"
)

print("Plot saved successfully!")

plt.close(fig)


# 8. Prepare resolution target data
resolution_pivot = sla.pivot(
    index="sla_tier",
    columns="severity",
    values="resolution_target_hours"
)

# 9. Define the desired order
resolution_pivot = resolution_pivot.reindex(
    index=tier_order,
    columns=severity_order
)

# 10. Create the plot
fig, ax = plt.subplots(figsize=(10, 6))

resolution_pivot.plot(
    kind="bar",
    ax=ax,
    width=0.8
)

# 11. Add title and labels
ax.set_title("Resolution Targets by SLA Tier")
ax.set_xlabel("SLA Tier")
ax.set_ylabel("Resolution Time (hours)")
ax.legend(title="Severity")
ax.tick_params(axis="x", rotation=0)

# 12. Display labels only for defined SLA targets
for container, severity in zip(
    ax.containers,
    resolution_pivot.columns,
    strict=True
):
    labels = [
        f"{value:.1f}" if pd.notna(value) else ""
        for value in resolution_pivot[severity]
    ]

    ax.bar_label(
        container,
        labels=labels,
        padding=3
    )

plt.close(fig)

print("Resolution targets plot saved successfully!")


# 14. Prepare escalation target data
escalation_pivot = sla.pivot(
    index="sla_tier",
    columns="severity",
    values="escalation_hours"
)

# 15. Keep the same order as the other SLA plots
escalation_pivot = escalation_pivot.reindex(
    index=tier_order,
    columns=severity_order
)

# 16. Create the plot
fig, ax = plt.subplots(figsize=(10, 6))

escalation_pivot.plot(
    kind="bar",
    ax=ax,
    width=0.8
)

# 17. Add title and labels
ax.set_title("Escalation Targets by SLA Tier")
ax.set_xlabel("SLA Tier")
ax.set_ylabel("Escalation Time (hours)")
ax.legend(title="Severity")
ax.tick_params(axis="x", rotation=0)

# 18. Display labels, excluding missing values
for container, severity in zip(
    ax.containers,
    escalation_pivot.columns,
    strict=True
):
    labels = [
        f"{value:.1f}" if pd.notna(value) else ""
        for value in escalation_pivot[severity]
    ]

    ax.bar_label(
        container,
        labels=labels,
        padding=3
    )

# 19. Save the figure
fig.tight_layout()
fig.savefig(
    "reports/figures/escalation_targets.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print("Escalation targets plot saved successfully!")
