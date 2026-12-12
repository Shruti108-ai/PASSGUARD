
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.units import inch
from datetime import datetime


def generate_pdf_report(password, result, filename="password_security_report.pdf"):

    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        rightMargin=50,
        leftMargin=50,
        topMargin=50,
        bottomMargin=50
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        textColor=colors.darkblue,
        fontSize=20
    )

    heading_style = ParagraphStyle(
        "Heading",
        parent=styles["Heading2"],
        textColor=colors.darkblue
    )

    story = []

    # Report title
    story.append(
        Paragraph("PASSWORD SECURITY REPORT", title_style)
    )

    story.append(Spacer(1, 20))

    # Date and time
    story.append(
        Paragraph(
            f"Generated on: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 20))

    # Security assessment
    story.append(
        Paragraph("Security Assessment", heading_style)
    )

    # Extract information from checker result
    strength = result.get("strength", "Not available")
    score = result.get("score", "Not available")
    entropy = result.get("entropy", "Not available")

    data = [
        ["Parameter", "Result"],
        ["Password Strength", str(strength)],
        ["Security Score", str(score)],
        ["Password Entropy", str(entropy)],
    ]

    table = Table(data, colWidths=[220, 220])

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 10),
        ("BACKGROUND", (0, 1), (-1, -1), colors.whitesmoke),
    ]))

    story.append(table)

    story.append(Spacer(1, 25))

    # Recommendations
    story.append(
        Paragraph("Security Recommendations", heading_style)
    )

    recommendations = [
        "Use a minimum of 12-16 characters.",
        "Include uppercase and lowercase letters.",
        "Include numbers and special characters.",
        "Avoid common passwords and personal information.",
        "Use a unique password for every account.",
        "Enable multi-factor authentication wherever possible."
    ]

    for recommendation in recommendations:
        story.append(
            Paragraph(
                f"&bull; {recommendation}",
                styles["Normal"]
            )
        )
        story.append(Spacer(1, 8))

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "Disclaimer: This report provides an automated "
            "password strength assessment. It does not guarantee "
            "protection against all security attacks.",
            styles["Italic"]
        )
    )

    doc.build(story)

    return filename
