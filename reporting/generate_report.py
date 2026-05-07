from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime
from pathlib import Path

def generate_pdf():
    out = Path("outputs/reports")
    out.mkdir(parents=True, exist_ok=True)

    filename = out / f"weekly_churn_report_{datetime.today().date()}.pdf"

    doc = SimpleDocTemplate(str(filename))
    styles = getSampleStyleSheet()

    story = []
    story.append(Paragraph("Weekly Churn Risk Report", styles["Title"]))
    story.append(Spacer(1,12))
    story.append(Paragraph("Automated operational risk analytics report.", styles["BodyText"]))

    doc.build(story)

    print(f"PDF generated: {filename}")

if __name__ == "__main__":
    generate_pdf()
