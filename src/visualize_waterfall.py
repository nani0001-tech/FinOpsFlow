import pandas as pd
import plotly.graph_objects as go

# Load cloud cost data
df = pd.read_parquet("data/processed/cloud_cost.parquet")

# Calculate total cost by service
service_costs = (
    df.groupby("service")["cost"]
    .sum()
    .sort_values(ascending=False)
)

# Prepare Waterfall chart data
labels = service_costs.index.tolist() + ["Total Cloud Spend"]
values = service_costs.values.tolist() + [0]
measures = ["relative"] * len(service_costs) + ["total"]

# Create Waterfall chart
fig = go.Figure(
    go.Waterfall(
        name="Cloud Cost",
        orientation="v",
        measure=measures,
        x=labels,
        y=values,
        text=[f"{value:,.2f}" for value in values[:-1]] + [
            f"{service_costs.sum():,.2f}"
        ],
        textposition="outside",
        connector={"line": {"color": "gray"}}
    )
)

# Configure layout
fig.update_layout(
    title="FinOpsFlow - Cloud Cost Breakdown by Service",
    xaxis_title="Cloud Services",
    yaxis_title="Cloud Cost",
    showlegend=False,
    width=1200,
    height=700
)

# Save interactive HTML
fig.write_html("data/processed/waterfall_cost_analysis.html")

print("Waterfall visualization created successfully!")
print("Total cloud cost:", round(service_costs.sum(), 2))
print("Services analyzed:", len(service_costs))
print("Output: data/processed/waterfall_cost_analysis.html")