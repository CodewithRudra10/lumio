import pandas as pd

from agents.scanner_agent import ScannerAgent
from agents.quality_agent import QualityAgent
from agents.cleaning_agent import CleaningAgent
from agents.report_agent import ReportAgent


class DataOrchestrator:

    def __init__(self):
        self.scanner = ScannerAgent()
        self.quality = QualityAgent()
        self.cleaner = CleaningAgent()
        self.reporter = ReportAgent()

    def run(self, file_path):

        df = pd.read_csv(file_path)

        scanner_report = self.scanner.scan_dataset(df)

        quality_report = self.quality.analyze_dataset(df)

        cleaned_df, cleaning_log = (
            self.cleaner.clean_dataset(df)
        )

        self.cleaner.save_cleaned_dataset(
            cleaned_df,
            "data/cleaned/cleaned_data.csv"
        )

        report = self.reporter.generate_report(
            scanner_report,
            quality_report,
            cleaning_log
        )

        self.reporter.save_report(report)

        return {
            "scanner_report": scanner_report,
            "quality_report": quality_report,
            "cleaning_log": cleaning_log,
            "cleaned_data": cleaned_df,
            "report": report
        }