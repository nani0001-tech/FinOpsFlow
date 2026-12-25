import matplotlib.pyplot as plt

teams = [
    "Platform-DevOps",
    "Engineering",
    "ML-Research",
    "Data-Analytics",
    "Marketing-Web"
]

costs = [306203.31, 254947.40, 204827.11, 98870.32, 61310.87]

plt.figure(figsize=(10, 5.5))
plt.barh(teams[::-1], costs[::-1])
plt.xlabel("Allocated Cloud Cost")
plt.title("Cloud Cost by Team – Shared Cost Allocation")
plt.tight_layout()
plt.savefig("data/processed/team_cost_chart.png", dpi=200)
plt.close()

print("Team-wise cost chart created successfully.")
