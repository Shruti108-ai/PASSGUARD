
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.platypus import Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from io import BytesIO
from datetime import datetime


def generate_security_report(result, entropy_result):

    buffer = BytesIO()

    pdf = canvas.Canvas(buffer, pagesize=A4)

    width, height = A4
    styles = getSampleStyleSheet()
    recommendation_style = styles["Normal"]
    recommendation_style.fontName = "Helvetica"
    recommendation_style.fontSize = 10
    recommendation_style.leading = 14

    # Title
    pdf.setFont("Helvetica-Bold", 20)
    pdf.drawString(50, height - 60, "Password Security Report")

    pdf.setFont("Helvetica", 10)
    pdf.drawString(
        50,
        height - 85,
        f"Generated: {datetime.now().strftime('%d-%m-%Y %H:%M')}"
    )

    # Security score
    y = height - 130

    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, y, "Password Strength Analysis")

    y -= 30

    pdf.setFont("Helvetica", 11)
    pdf.drawString(50, y, f'Score: {result["score"]}/4')

    y -= 20
    pdf.drawString(50, y, f'Strength: {result["strength"]}')

    y -= 20
    common_status = (
        "Yes" if result["common_password_detected"] else "No"
    )

    pdf.drawString(
        50,
        y,
        f"Common Password Detected: {common_status}"
    )

    # Character analysis
    y -= 40

    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, y, "Character Analysis")

    y -= 25

    pdf.setFont("Helvetica", 11)

    for name, passed in result["checks"].items():

        status = "Passed" if passed else "Not Passed"

        pdf.drawString(
            60,
            y,
            f"{name.title()}: {status}"
        )

        y -= 20

    # Entropy analysis
    y -= 20

    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, y, "Entropy Analysis")

    y -= 25

    pdf.setFont("Helvetica", 11)

    pdf.drawString(
        50,
        y,
        f'Estimated Entropy: {entropy_result["entropy"]} bits'
    )

    y -= 20

    pdf.drawString(
        50,
        y,
        f'Entropy Strength: {entropy_result["strength"]}'
    )

    y -= 20

    pdf.drawString(
        50,
        y,
        f'Estimated Guesses: {entropy_result["guesses"]:,.0f}'
    )

    # Recommendations
    y -= 40

    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, y, "Security Recommendations")

    y -= 25

    pdf.setFont("Helvetica", 10)

    
    for suggestion in result["suggestions"]:

        paragraph = Paragraph(
            "- " + suggestion,
            recommendation_style
        )

        paragraph_width, paragraph_height = paragraph.wrap(
            width - 120,
            height
        )

        if y - paragraph_height < 70:
            pdf.showPage()
            y = height - 60

        paragraph.drawOn(
            pdf,
            60,
            y - paragraph_height
        )

        y -= paragraph_height + 10



    # Footer
    pdf.setFont("Helvetica-Oblique", 9)
    pdf.drawString(
        50,
        35,
        "Password Security Analyzer | Confidential"
    )

    pdf.save()

    buffer.seek(0)

    return buffer.getvalue()
