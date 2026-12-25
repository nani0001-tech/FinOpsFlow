from pptx import Presentation
from pptx.util import Inches, Pt

ppt = "FINOPSFLOW_FINAL_PRESENTATION.pptx"
chart = "data/processed/service_cost_chart.png"

prs = Presentation(ppt)
slide = prs.slides[10]

# Resize and reposition the six existing bullet points.
for shape in slide.shapes:
    if shape.has_text_frame and shape.text.startswith("• "):
        shape.left = Inches(0.7)
        shape.width = Inches(6.1)
        for paragraph in shape.text_frame.paragraphs:
            for run in paragraph.runs:
                run.font.size = Pt(15)

# Add the service-wise cost chart.
slide.shapes.add_picture(
    chart,
    Inches(7.0),
    Inches(1.55),
    width=Inches(5.8)
)

prs.save(ppt)
print("Business Insights slide updated with service cost chart.")
