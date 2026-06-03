from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

pdf = SimpleDocTemplate("Security_Report.pdf")

styles = getSampleStyleSheet()

content = []

content.append(
    Paragraph(
        "CyberShield AI Security Report",
        styles["Title"]
    )
)

content.append(Spacer(1,12))

content.append(
    Paragraph(
        "Detected Threats:",
        styles["Heading2"]
    )
)

content.append(
    Paragraph(
        "hacker1 - MEDIUM Threat",
        styles["Normal"]
    )
)

content.append(
    Paragraph(
        "hacker2 - HIGH Threat",
        styles["Normal"]
    )
)

pdf.build(content)

print("PDF Report Generated Successfully!")