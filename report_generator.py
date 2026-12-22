from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from io import BytesIO


def generate_report(score, skills, breakdown, suggestions):

    buffer = BytesIO()

    pdf = SimpleDocTemplate(
        buffer,
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph("AI Resume Analysis Report", styles["Title"])
    )

    content.append(Spacer(1, 20))

    content.append(
        Paragraph(f"Resume Score: {score}/100", styles["Heading2"])
    )

    content.append(Spacer(1, 15))

    content.append(
        Paragraph("Technical Skills", styles["Heading2"])
    )

    content.append(
        Paragraph(", ".join(skills) if skills else "None identified",
                  styles["Normal"])
    )

    content.append(Spacer(1, 20))

    content.append(
        Paragraph("Score Breakdown", styles["Heading2"])
    )

    data = [["Category", "Score"]]

    for category, marks in breakdown.items():
        data.append([category, f"{marks}"])

    table = Table(data)

    table.setStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8)
    ])

    content.append(table)

    content.append(Spacer(1, 20))

    content.append(
        Paragraph("Improvement Suggestions", styles["Heading2"])
    )

    if suggestions:

        for suggestion in suggestions:

            content.append(
                Paragraph("• " + suggestion, styles["Normal"])
            )

            content.append(Spacer(1, 8))

    else:

        content.append(
            Paragraph("No suggestions available.", styles["Normal"])
        )

    pdf.build(content)

    buffer.seek(0)

    return buffer.getvalue()