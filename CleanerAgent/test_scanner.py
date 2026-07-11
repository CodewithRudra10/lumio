import pandas as pd
from agents.scanner_agent import ScannerAgent

df = pd.read_csv("data/raw/sample.csv")

agent = ScannerAgent()

report = agent.scan_dataset(df)

print("\nDataset Scan Report:\n")

for key, value in report.items():
    print(f"{key}: {value}")