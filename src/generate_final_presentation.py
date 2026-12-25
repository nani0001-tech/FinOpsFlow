from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "FINOPSFLOW_FINAL_PRESENTATION.pptx"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

NAVY = RGBColor(18, 38, 63)
BLUE = RGBColor(40, 105, 170)
LIGHT = RGBColor(238, 244, 250)
WHITE = RGBColor(255, 255, 255)
DARK = RGBColor(35, 45, 58)
GREEN = RGBColor(35, 135, 100)

def add_bg(slide):
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = LIGHT
    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.16)
    )
    bar.fill.solid()
    bar.fill.fore_color.rgb = BLUE
    bar.line.fill.background()

def add_text(slide, text, x, y, w, h, size=20, color=DARK,
             bold=False, align=PP_ALIGN.LEFT):
    box = slide.shapes.add_textbox(
        Inches(x), Inches(y), Inches(w), Inches(h)
    )
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.08)
    tf.margin_right = Inches(0.08)
    tf.margin_top = Inches(0.05)
    tf.margin_bottom = Inches(0.05)
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = align
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.font.name = "Aptos"
    return box

def add_footer(slide, number):
    add_text(slide, "FINOPSFLOW | FINAL PROJECT PRESENTATION",
             0.5, 7.13, 10, 0.2, 9, BLUE)
    add_text(slide, str(number), 12.2, 7.1, 0.5, 0.2, 9, BLUE,
             align=PP_ALIGN.RIGHT)

def add_slide(title, bullets, subtitle=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide)
    add_text(slide, title, 0.65, 0.48, 12, 0.65, 27, NAVY, True)
    if subtitle:
        add_text(slide, subtitle, 0.7, 1.2, 11.8, 0.45, 13, BLUE)
    y = 1.8 if subtitle else 1.55
    for item in bullets:
        add_text(slide, "• " + item, 0.9, y, 11.5, 0.65, 18, DARK)
        y += 0.82
    add_footer(slide, len(prs.slides))
    return slide

# Slide 1: Cover
slide = prs.slides.add_slide(prs.slide_layouts[6])
slide.background.fill.solid()
slide.background.fill.fore_color.rgb = NAVY
add_text(slide, "FINOPSFLOW", 1.0, 1.55, 11.3, 0.8, 38, WHITE,
         True, PP_ALIGN.CENTER)
add_text(slide, "Cloud Cost Intelligence & Unit Economics Engine",
         1.0, 2.5, 11.3, 0.6, 22, WHITE, False, PP_ALIGN.CENTER)
add_text(slide, "FINAL PROJECT PRESENTATION",
         1.0, 3.55, 11.3, 0.5, 17, RGBColor(170, 205, 235),
         True, PP_ALIGN.CENTER)
add_text(slide, "Infotact Solutions | Data Associate L1 Intern | Data Analytics",
         1.0, 5.35, 11.3, 0.5, 15, WHITE, False, PP_ALIGN.CENTER)
add_text(slide, "GitHub: github.com/nani0001-tech/FinOpsFlow",
         1.0, 6.05, 11.3, 0.4, 13, WHITE, False, PP_ALIGN.CENTER)

add_slide("1. Project Overview", [
    "FinOpsFlow is a cloud cost intelligence and unit economics analytics project.",
    "Processes 66,427 cloud billing records across eight services.",
    "Analyzes spending across teams, regions, services and time.",
    "Combines data engineering, analytics, anomaly detection and visualization.",
    "Provides business insights through an interactive financial dashboard."
])

add_slide("2. Problem Statement", [
    "Cloud billing data can be distributed across services, teams and regions.",
    "Raw billing records require cleaning and validation.",
    "Understanding cost allocation and spending trends can be difficult.",
    "Unusual spending patterns may require further investigation.",
    "FinOpsFlow organizes these activities in a structured analytics workflow."
])

add_slide("3. Project Objectives", [
    "Clean and validate cloud billing data.",
    "Build an analytical database using DuckDB.",
    "Transform billing information using dbt.",
    "Implement initial FOCUS candidate standardization.",
    "Calculate unit economics using operational usage data.",
    "Detect unusual spending and visualize cloud costs."
])

add_slide("4. Technology Stack", [
    "Python and Pandas – data processing and analysis.",
    "PyArrow and Parquet – efficient data storage.",
    "DuckDB – analytical database.",
    "dbt Core and dbt-duckdb – transformations and tests.",
    "Scikit-learn – Isolation Forest anomaly detection.",
    "Plotly and Streamlit – interactive visualizations and dashboard.",
    "Requests, Git and GitHub – webhook notifications and version control."
])

add_slide("5. System Architecture", [
    "CSV cloud billing dataset – data input.",
    "Python and Pandas – inspection, cleaning and validation.",
    "Parquet and DuckDB – analytical data storage.",
    "dbt – daily cost, allocation, unit economics and FOCUS candidate models.",
    "Python analytics – cost analysis and anomaly detection.",
    "Plotly and Streamlit – visualizations and financial dashboard.",
    "Webhook integration – anomaly notification testing."
])

add_slide("6. Data Processing and Analysis", [
    "Dataset size: 66,427 records and 11 columns.",
    "Missing instance_type values handled during cleaning.",
    "Cleaned data converted into Parquet format.",
    "DuckDB database configured for analytical queries.",
    "Total cloud expenditure: 926,159.01.",
    "Analysis period: January 2023 to June 2024."
])

add_slide("7. FOCUS and Unit Economics", [
    "Implemented an initial candidate mapping for FOCUS fields.",
    "Prepared candidate billing data in Parquet format.",
    "Integrated FOCUS candidate staging into dbt.",
    "Prepared operational DAU and API call information.",
    "Allocated shared cloud costs using usage information.",
    "Combined expenditure and operational usage for team-level analysis.",
    "The mapping is not verified for complete FOCUS 1.0 compliance."
])

add_slide("8. Anomaly Detection and Alerts", [
    "Algorithm: Isolation Forest.",
    "Model parameters: 100 estimators, contamination 0.03.",
    "Analyzed 547 daily observations.",
    "Detected seven high-cost anomalies.",
    "Redshift anomaly-period average increased by 165.41%.",
    "Webhook test: seven successful deliveries, zero failures.",
    "Anomaly observations are not confirmed billing errors."
])

add_slide("9. Financial Dashboard", [
    "Total cloud spending and summary metrics.",
    "Daily cloud spending trend.",
    "Service-wise and team-wise cost analysis.",
    "Unit economics information.",
    "Sankey visualization for cost allocation.",
    "Waterfall visualization for cost breakdown.",
    "Streamlit dashboard launched and visually verified."
])

add_slide("10. Business Insights", [
    "Total cloud spending: 926,159.01.",
    "Platform-DevOps is the highest-spending team in raw billing analysis.",
    "us-east-1 is the highest-spending region.",
    "EBS is the largest service cost contributor.",
    "EBS and EC2 together account for approximately 62.45% of total cost.",
    "Investigate EBS storage, EC2 utilization, Redshift and CloudFront usage."
])

add_slide("11. Results and Conclusion", [
    "Processed and analyzed 66,427 billing records.",
    "All nine configured dbt tests passed.",
    "Created FOCUS candidate and unit economics transformations.",
    "Implemented anomaly detection and tested webhook alerts.",
    "Developed Sankey and Waterfall visualizations.",
    "Built and verified the interactive Streamlit dashboard.",
    "FinOpsFlow supports structured cloud cost analysis and investigation."
])

add_slide("12. Future Scope", [
    "Integrate live cloud billing APIs.",
    "Validate mapping against the complete FOCUS specification.",
    "Integrate production notification services.",
    "Explore cloud cost forecasting.",
    "Add more operational usage metrics.",
    "Deploy the dashboard to a production environment."
])

prs.save(OUTPUT)
print(f"Presentation created successfully: {OUTPUT}")
print(f"Total slides: {len(prs.slides)}")
