# Day 6 - Sankey Cost Flow Visualization

**Project:** FinOpsFlow - Cloud Cost Intelligence & Unit Economics Engine

## Objective
Create an interactive Sankey diagram to visualize cloud spending distribution across teams and cloud services.

## Tasks Completed

### 1. Sankey Data Preparation
- Used the existing `sankey_cost_flow.csv` dataset.
- Verified the source, target, and value columns.
- Confirmed 5 teams and 20 team-to-service flows.
- Total cloud cost: 926,159.01.

### 2. Plotly Installation
- Installed Plotly using pip.
- Installed version: 7.2.0.
- Added Plotly to requirements.txt.

### 3. Sankey Visualization
- Created `src/visualize_sankey.py`.
- Used Plotly Graph Objects to create the Sankey diagram.
- Created nodes for teams and cloud services.
- Connected spending flows between the nodes.
- Added an interactive HTML output.

### 4. Total Cost Validation
- Identified that summing all links counted the spending twice because the diagram contains two flow stages.
- Corrected the total calculation to exclude the Total Cloud Spend source links.
- Verified total cloud cost: 926,159.01.

### 5. Visualization Testing
- Generated `data/processed/sankey_cost_flow.html`.
- Opened the HTML file in a browser.
- Verified that team and service nodes and spending flows are displayed correctly.

## Files Created or Updated

- `src/visualize_sankey.py`
- `data/processed/sankey_cost_flow.html`
- `requirements.txt`
- `DAY6_WORK.md`

## Final Outcome

Successfully created and tested an interactive Sankey visualization showing cloud cost distribution from total cloud spending to teams and from teams to cloud services.

**Status:** Completed