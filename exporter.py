from pathlib import Path
from docx import Document
from docx.shared import Pt
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)


def _dict_to_text(data: dict) -> str:
    blocks = []
    for key, value in data.items():
        title = key.replace("_", " ").title()
        blocks.append(f"{title}\n{value}")
    return "\n\n".join(blocks)


def export_docx(title: str, content: str | dict, filename: str) -> str:
    path = OUTPUT_DIR / filename
    doc = Document()
    doc.add_heading(title, level=1)

    if isinstance(content, dict):
        content = _dict_to_text(content)

    for block in content.split("\n\n"):
        cleaned = block.strip()
        if cleaned:
            p = doc.add_paragraph()
            r = p.add_run(cleaned)
            r.font.size = Pt(10.5)

    doc.save(path)
    return str(path)


def export_pdf(title: str, content: str | dict, filename: str) -> str:
    path = OUTPUT_DIR / filename

    if isinstance(content, dict):
        content = _dict_to_text(content)

    c = canvas.Canvas(str(path), pagesize=A4)
    width, height = A4
    y = height - 50

    c.setFillColor(colors.HexColor("#1F4E78"))
    c.setFont("Helvetica-Bold", 16)
    c.drawString(40, y, title)
    y -= 30

    c.setFillColor(colors.black)
    c.setFont("Helvetica", 10)

    for line in content.splitlines():
        current = line.strip() or " "
        while len(current) > 105:
            if y < 60:
                c.showPage()
                y = height - 50
                c.setFont("Helvetica", 10)
            c.drawString(40, y, current[:105])
            current = current[105:]
            y -= 14

        if y < 60:
            c.showPage()
            y = height - 50
            c.setFont("Helvetica", 10)

        c.drawString(40, y, current)
        y -= 14

    c.save()
    return str(path)


def export_metrics_xlsx(metrics: dict, filename: str) -> str:
    path = OUTPUT_DIR / filename
    wb = Workbook()

    fill = PatternFill("solid", fgColor="1F4E78")
    font = Font(bold=True, color="FFFFFF")

    ws_summary = wb.active
    ws_summary.title = "Resumo"
    ws_summary["A1"] = "Métrica"
    ws_summary["B1"] = "Valor"
    ws_summary["A1"].fill = fill
    ws_summary["B1"].fill = fill
    ws_summary["A1"].font = font
    ws_summary["B1"].font = font

    row = 2
    for key, value in metrics.get("totals", {}).items():
        ws_summary[f"A{row}"] = key
        ws_summary[f"B{row}"] = value
        row += 1

    ws_campaigns = wb.create_sheet("Campanhas")
    campaigns = metrics.get("campaign_breakdown", [])

    if campaigns:
        headers = list(campaigns[0].keys())
        for i, h in enumerate(headers, start=1):
            cell = ws_campaigns.cell(row=1, column=i)
            cell.value = h
            cell.fill = fill
            cell.font = font
            cell.alignment = Alignment(horizontal="center")

        for r, item in enumerate(campaigns, start=2):
            for cidx, h in enumerate(headers, start=1):
                ws_campaigns.cell(row=r, column=cidx, value=item.get(h))

    wb.save(path)
    return str(path)