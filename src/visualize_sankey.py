import pandas as pd
import plotly.graph_objects as go

# Load Sankey data
df = pd.read_csv("data/processed/sankey_cost_flow.csv")

# Create unique node labels
labels = list(pd.unique(df[["source", "target"]].values.ravel()))

# Map labels to node indexes
node_indices = {label: index for index, label in enumerate(labels)}

# Convert source and target names to indexes
source = df["source"].map(node_indices).tolist()
target = df["target"].map(node_indices).tolist()
value = df["value"].tolist()

# Create Sankey diagram
fig = go.Figure(
    data=[
        go.Sankey(
            node=dict(
                pad=20,
                thickness=20,
                line=dict(color="black", width=0.5),
                label=labels
            ),
            link=dict(
                source=source,
                target=target,
                value=value
            )
        )
    ]
)

# Set chart title and layout
fig.update_layout(
    title_text="FinOpsFlow - Cloud Cost Flow by Team and Service",
    font_size=12,
    width=1100,
    height=650
)

# Save interactive HTML
fig.write_html("data/processed/sankey_cost_flow.html")

print("Sankey visualization created successfully!")
total_cost = df[df["source"] != "Total Cloud Spend"]["value"].sum()
print("Total cloud cost:", round(total_cost, 2))
print("Output: data/processed/sankey_cost_flow.html")