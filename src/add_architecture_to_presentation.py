from pptx import Presentation
from pptx.util import Inches, Pt

ppt = "FINOPSFLOW_FINAL_PRESENTATION.pptx"
image = "data/processed/system_architecture.png"

prs = Presentation(ppt)
slide = prs.slides[5]

for shape in slide.shapes:
    if shape.has_text_frame and shape.text.startswith("• "):
        shape.left = Inches(0.7)
        shape.width = Inches(5.2)
        for paragraph in shape.text_frame.paragraphs:
            for run in paragraph.runs:
                run.font.size = Pt(14)

slide.shapes.add_picture(
    image,
    Inches(6.0),
    Inches(1.65),
    width=Inches(6.8)
)

prs.save(ppt)
print("Architecture diagram added to System Architecture slide.")
