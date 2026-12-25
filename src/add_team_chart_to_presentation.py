from pptx import Presentation
from pptx.util import Inches, Pt

ppt = "FINOPSFLOW_FINAL_PRESENTATION.pptx"
image = "data/processed/team_cost_chart.png"

prs = Presentation(ppt)
slide = prs.slides[9]

for shape in slide.shapes:
    if shape.has_text_frame and shape.text.startswith("• "):
        shape.left = Inches(0.7)
        shape.width = Inches(5.5)
        shape.height = Inches(0.55)
        for paragraph in shape.text_frame.paragraphs:
            for run in paragraph.runs:
                run.font.size = Pt(13)

slide.shapes.add_picture(
    image,
    Inches(6.5),
    Inches(2.0),
    width=Inches(6.2)
)

prs.save(ppt)
print("Team-wise cost chart added to Financial Dashboard slide.")
