from pathlib import Path
import re
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table,
    TableStyle, PageBreak, KeepTogether
)

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "FINAL_PROJECT_REPORT.md"
OUTPUT = ROOT / "FINAL_PROJECT_REPORT.pdf"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="ReportTitle", parent=styles["Title"],
    fontSize=25, leading=32, alignment=TA_CENTER,
    textColor=colors.HexColor("#17365D"), spaceAfter=18
))
styles.add(ParagraphStyle(
    name="ReportSubtitle", parent=styles["Normal"],
    fontSize=14, leading=20, alignment=TA_CENTER,
    textColor=colors.HexColor("#40566F")
))
styles.add(ParagraphStyle(
    name="Section", parent=styles["Heading1"],
    fontSize=16, leading=21, textColor=colors.HexColor("#17365D"),
    spaceBefore=14, spaceAfter=9, keepWithNext=True
))
styles.add(ParagraphStyle(
    name="Subsection", parent=styles["Heading2"],
    fontSize=12, leading=16, textColor=colors.HexColor("#24527A"),
    spaceBefore=10, spaceAfter=6, keepWithNext=True
))
styles.add(ParagraphStyle(
    name="BodyCustom", parent=styles["BodyText"],
    fontSize=9.5, leading=14, spaceAfter=7
))
styles.add(ParagraphStyle(
    name="TableCell", parent=styles["BodyText"],
    fontSize=8, leading=10
))
styles.add(ParagraphStyle(
    name="TableHeader", parent=styles["BodyText"],
    fontSize=8, leading=10, textColor=colors.white
))

def page_number(canvas, document):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawString(20 * mm, 12 * mm, "FinOpsFlow - Final Project Report")
    canvas.drawRightString(190 * mm, 12 * mm, f"Page {document.page}")
    canvas.restoreState()

def inline_format(text):
    text = escape(text.strip())
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"\*(.+?)\*", r"<i>\1</i>", text)
    text = re.sub(r"`(.+?)`", r"<font name='Courier'>\1</font>", text)
    return text

if not SOURCE.exists():
    raise FileNotFoundError(f"Report not found: {SOURCE}")

lines = SOURCE.read_text(encoding="utf-8-sig").splitlines()
story = []

story.append(Spacer(1, 48 * mm))
story.append(Paragraph("FINOPSFLOW", styles["ReportTitle"]))
story.append(Paragraph(
    "Cloud Cost Intelligence &amp; Unit Economics Engine",
    styles["ReportSubtitle"]
))
story.append(Spacer(1, 15 * mm))
story.append(Paragraph(
    "FINAL PROJECT REPORT",
    ParagraphStyle(
        "CoverLabel", parent=styles["Heading2"],
        alignment=TA_CENTER, textColor=colors.HexColor("#24527A")
    )
))
story.append(Spacer(1, 35 * mm))
story.append(Paragraph(
    "Organization: Infotact Solutions<br/>"
    "Internship Role: Data Associate L1 Intern<br/>"
    "Domain: Data Analytics<br/>"
    "GitHub: github.com/nani0001-tech/FinOpsFlow",
    ParagraphStyle(
        "CoverInfo", parent=styles["Normal"],
        alignment=TA_CENTER, leading=20, fontSize=10
    )
))
story.append(PageBreak())

i = 0
while i < len(lines):
    line = lines[i].strip()

    if not line:
        i += 1
        continue

    if line.startswith("# "):
        i += 1
        continue

    if line.startswith("## "):
        i += 1
        continue

    if line.startswith("### "):
        story.append(Paragraph(inline_format(line[4:]), styles["Section"]))
        i += 1
        continue

    if line.startswith("#### "):
        story.append(Paragraph(inline_format(line[5:]), styles["Subsection"]))
        i += 1
        continue

    if line.startswith("|"):
        table_lines = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            table_lines.append(lines[i].strip())
            i += 1

        rows = []
        for table_line in table_lines:
            cells = [c.strip() for c in table_line.strip("|").split("|")]
            if all(re.fullmatch(r":?-{3,}:?", c or "---") for c in cells):
                continue
            rows.append(cells)

        if rows:
            width = max(len(row) for row in rows)
            data = []
            for row_index, row in enumerate(rows):
                row += [""] * (width - len(row))
                style = styles["TableHeader"] if row_index == 0 else styles["TableCell"]
                data.append([Paragraph(inline_format(cell), style) for cell in row])

            table = Table(data, repeatRows=1, hAlign="LEFT")
            table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#24527A")),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#B8C5D1")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1),
                 [colors.white, colors.HexColor("#F2F6FA")]),
            ]))
            story.append(table)
            story.append(Spacer(1, 7))
        continue

    if re.match(r"^\d+\.\s+", line):
        text = re.sub(r"^\d+\.\s+", "", line)
        story.append(Paragraph("• " + inline_format(text), styles["BodyCustom"]))
        i += 1
        continue

    if line.startswith("- "):
        story.append(Paragraph("• " + inline_format(line[2:]), styles["BodyCustom"]))
        i += 1
        continue

    story.append(Paragraph(inline_format(line), styles["BodyCustom"]))
    i += 1

document = SimpleDocTemplate(
    str(OUTPUT),
    pagesize=A4,
    rightMargin=20 * mm,
    leftMargin=20 * mm,
    topMargin=20 * mm,
    bottomMargin=20 * mm,
    title="FinOpsFlow - Final Project Report",
    author="FinOpsFlow Project Team"
)

document.build(story, onFirstPage=page_number, onLaterPages=page_number)
print(f"PDF created successfully: {OUTPUT}")
