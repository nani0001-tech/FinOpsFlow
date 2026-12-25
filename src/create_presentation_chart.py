import matplotlib.pyplot as plt

services = ["EBS", "EC2", "SageMaker", "S3", "CloudFront", "RDS", "Redshift", "Lambda"]
costs = [393810.13, 184565.00, 110512.81, 88571.64, 60431.22, 45540.02, 40024.03, 2704.18]

plt.figure(figsize=(11, 6))
plt.barh(services[::-1], costs[::-1])
plt.xlabel("Cloud Cost")
plt.title("Cloud Cost by Service")
plt.tight_layout()
plt.savefig("data/processed/service_cost_chart.png", dpi=200)
plt.close()

print("Service cost chart created successfully.")
