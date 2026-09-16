from pathlib import Path
from jinja2 import Environment, FileSystemLoader

from database.database import get_findings


def generate_report():

    # Create reports folder if it doesn't exist
    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)

    # Load the HTML template
    environment = Environment(
        loader=FileSystemLoader("templates")
    )

    template = environment.get_template("report.html")

    # Get findings from SQLite database
    findings = get_findings()

    # Put findings into the HTML template
    html = template.render(
        findings=findings
    )

    # Save final report
    report_file = reports_dir / "report.html"

    report_file.write_text(
        html,
        encoding="utf-8"
    )

    print(f"[+] Report generated: {report_file}")

    return report_file