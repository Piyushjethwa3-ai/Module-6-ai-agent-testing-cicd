import json
from pathlib import Path

REPORTS_DIR = Path("reports")
SUMMARY_FILE = REPORTS_DIR / "failure-summary.md"


def main() -> None:
    REPORTS_DIR.mkdir(exist_ok=True)
    xml_reports = sorted(REPORTS_DIR.glob("*.xml"))
    payload = {
        "report_count": len(xml_reports),
        "reports": [report.name for report in xml_reports],
    }

    (REPORTS_DIR / "report-index.json").write_text(
        json.dumps(payload, indent=2),
        encoding="utf-8",
    )

    SUMMARY_FILE.write_text(
        "# AI Agent Test Report\n\n"
        f"Generated report index for {len(xml_reports)} pytest report file(s).\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
