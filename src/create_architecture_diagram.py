import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = plt.subplots(figsize=(13, 6))
ax.set_xlim(0, 13)
ax.set_ylim(0, 6)
ax.axis("off")

stages = [
    (0.3, 3.7, "CSV Dataset", "Cloud billing data"),
    (2.4, 3.7, "Python + Pandas", "Cleaning and validation"),
    (4.5, 3.7, "Parquet + DuckDB", "Analytical storage"),
    (6.6, 3.7, "dbt Models", "Cost and unit economics"),
    (8.7, 3.7, "Analytics", "Anomaly detection"),
    (10.8, 3.7, "Streamlit", "Financial dashboard"),
]

for x, y, title, subtitle in stages:
    box = FancyBboxPatch(
        (x, y), 1.8, 1.25,
        boxstyle="round,pad=0.08",
        linewidth=1.5,
        edgecolor="#245B8F",
        facecolor="#EAF2FA"
    )
    ax.add_patch(box)
    ax.text(x + 0.9, y + 0.82, title, ha="center",
            va="center", fontsize=10, weight="bold")
    ax.text(x + 0.9, y + 0.38, subtitle, ha="center",
            va="center", fontsize=8, wrap=True)

for i in range(len(stages) - 1):
    x1 = stages[i][0] + 1.85
    x2 = stages[i + 1][0] - 0.05
    ax.add_patch(FancyArrowPatch(
        (x1, 4.32), (x2, 4.32),
        arrowstyle="->", mutation_scale=15,
        linewidth=1.5, color="#245B8F"
    ))

ax.text(6.5, 2.65, "Additional project components",
        ha="center", fontsize=13, weight="bold")

components = [
    (2.0, "FOCUS candidate mapping"),
    (5.0, "Shared cost allocation"),
    (8.0, "Webhook notifications"),
]

for x, label in components:
    ax.text(x, 1.8, label, ha="center", fontsize=10,
            bbox=dict(boxstyle="round,pad=0.5",
                      facecolor="#F0F5E9", edgecolor="#548235"))

ax.set_title("FinOpsFlow – System Architecture",
             fontsize=17, weight="bold", pad=20)

plt.tight_layout()
plt.savefig("data/processed/system_architecture.png",
            dpi=220, bbox_inches="tight")
plt.close()

print("System architecture diagram created successfully.")
