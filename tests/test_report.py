from reporting.generate_report import generate_pdf
from pathlib import Path
from datetime import datetime

def test_pdf_created():
    generate_pdf()
    filename = Path(f"outputs/reports/weekly_churn_report_{datetime.today().date()}.pdf")
    assert filename.exists()
