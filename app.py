from pathlib import Path

import duckdb
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import streamlit as st


st.set_page_config(
    page_title="FinOpsFlow Dashboard",
    page_icon="??",
    layout="wide"
)

DB_PATH = Path("data/processed/finopsflow.duckdb")

st.title("FinOpsFlow")
st.subheader("Cloud Cost Intelligence Dashboard")

if not DB_PATH.exists():
    st.error("DuckDB database not found.")
    st.stop()


@st.cache_data
def load_data():
    connection = duckdb.connect(str(DB_PATH), read_only=True)

    total_cost = connection.execute(
        "SELECT SUM(cost) FROM cloud_costs"
    ).fetchone()[0]

    service_costs = connection.execute("""
        SELECT service, SUM(cost) AS total_cost
        FROM cloud_costs
        GROUP BY service
        ORDER BY total_cost DESC
    """).fetchdf()

    team_economics = connection.execute("""
        SELECT *
        FROM unit_economics
        ORDER BY total_cloud_cost DESC
    """).fetchdf()

    daily_costs = connection.execute("""
        SELECT usage_date, SUM(total_cost) AS total_cost
        FROM daily_cloud_cost
        GROUP BY usage_date
        ORDER BY usage_date
    """).fetchdf()

    sankey_data = connection.execute("""
        SELECT source, target, value
        FROM sankey_cost_flow
    """).fetchdf()

    connection.close()

    return total_cost, service_costs, team_economics, daily_costs, sankey_data


try:
    total_cost, service_costs, team_economics, daily_costs, sankey_data = load_data()
except Exception as error:
    st.error(f"Unable to load dashboard data: {error}")
    st.stop()


# KPI summary
total_teams = team_economics["team"].nunique()
total_services = service_costs["service"].nunique()

col1, col2, col3 = st.columns(3)

col1.metric("Total Cloud Cost", f"{total_cost:,.2f}")
col2.metric("Teams", total_teams)
col3.metric("Cloud Services", total_services)

st.divider()


# Daily cloud spending
st.header("Daily Cloud Spending")

daily_costs["usage_date"] = pd.to_datetime(daily_costs["usage_date"])

daily_chart = px.line(
    daily_costs,
    x="usage_date",
    y="total_cost",
    title="Daily Cloud Cost Trend",
    labels={
        "usage_date": "Date",
        "total_cost": "Cloud Cost"
    }
)

st.plotly_chart(daily_chart, width="stretch")

st.divider()


# Cost by service
st.header("Cloud Cost by Service")

service_chart = px.bar(
    service_costs,
    x="service",
    y="total_cost",
    title="Total Cost by Cloud Service",
    labels={
        "service": "Service",
        "total_cost": "Cloud Cost"
    }
)

st.plotly_chart(service_chart, width="stretch")

st.dataframe(service_costs, width="stretch", hide_index=True)

st.divider()


# Team cost and unit economics
st.header("Team Cost and Unit Economics")

st.dataframe(team_economics, width="stretch", hide_index=True)

team_chart = px.bar(
    team_economics,
    x="team",
    y="total_cloud_cost",
    title="Cloud Cost by Team",
    labels={
        "team": "Team",
        "total_cloud_cost": "Cloud Cost"
    }
)

st.plotly_chart(team_chart, width="stretch")

st.divider()


# Sankey cost flow
st.header("Cloud Cost Allocation - Sankey Diagram")

labels = list(
    pd.unique(sankey_data[["source", "target"]].values.ravel())
)

node_indices = {
    label: index for index, label in enumerate(labels)
}

sankey_chart = go.Figure(
    data=[
        go.Sankey(
            node=dict(
                pad=20,
                thickness=20,
                label=labels
            ),
            link=dict(
                source=sankey_data["source"].map(node_indices),
                target=sankey_data["target"].map(node_indices),
                value=sankey_data["value"]
            )
        )
    ]
)

sankey_chart.update_layout(
    title="Cloud Cost Flow by Team and Service",
    height=600
)

st.plotly_chart(sankey_chart, width="stretch")

st.divider()


# Waterfall cost breakdown
st.header("Cloud Cost Breakdown - Waterfall Chart")

waterfall_labels = service_costs["service"].tolist() + ["Total Cloud Spend"]

waterfall_values = service_costs["total_cost"].tolist() + [0]

waterfall_measures = ["relative"] * len(service_costs) + ["total"]

waterfall_chart = go.Figure(
    go.Waterfall(
        measure=waterfall_measures,
        x=waterfall_labels,
        y=waterfall_values,
        text=[
            f"{value:,.2f}" for value in waterfall_values[:-1]
        ] + [f"{total_cost:,.2f}"],
        textposition="outside"
    )
)

waterfall_chart.update_layout(
    title="Cloud Cost Breakdown by Service",
    yaxis_title="Cloud Cost",
    showlegend=False,
    height=600
)

st.plotly_chart(waterfall_chart, width="stretch")

st.caption("FinOpsFlow | Cloud Cost Intelligence & Unit Economics Engine")

