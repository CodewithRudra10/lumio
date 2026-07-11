from datetime import datetime
from typing import Dict


class ReportAgent:
    """
    Generates a markdown report of dataset analysis.
    """

    def generate_report(
        self,
        scanner_report: Dict,
        quality_report: Dict,
        cleaning_log: Dict
    ) -> str:

        report = f"""
# Lumio Dataset Report

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

---

## Dataset Summary

- Rows: {scanner_report['rows']}
- Columns: {scanner_report['columns']}
- Duplicate Rows: {quality_report['duplicate_rows']}
- Quality Score: {quality_report['quality_score']}/100

---

## Column Names

{', '.join(scanner_report['column_names'])}

---

## Missing Values

{quality_report['missing_values']}

---

## Missing Percentages

{quality_report['missing_percentages']}

---

## Outliers

{quality_report['outliers']}

---

## Cleaning Actions

{cleaning_log}

---
"""

        return report
    
    def save_report(
        self,
        report: str,
        path: str = "data/reports/report.md"
    ):

            with open(path, "w", encoding="utf-8") as f:
                f.write(report)     