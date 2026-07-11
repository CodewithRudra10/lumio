import pandas as pd

from agents.scanner_agent import ScannerAgent
from agents.quality_agent import QualityAgent
from agents.cleaning_agent import CleaningAgent
from agents.recommendation_agent import RecommendationAgent


df = pd.read_csv(
    "data/raw/sample.csv"
)

scanner = ScannerAgent()
quality = QualityAgent()
cleaner = CleaningAgent()
recommender = RecommendationAgent()

scanner_report = scanner.scan_dataset(df)
quality_report = quality.analyze_dataset(df)
_, cleaning_log = cleaner.clean_dataset(df)

response = recommender.get_recommendations(
    scanner_report,
    quality_report,
    cleaning_log
)

print(response)