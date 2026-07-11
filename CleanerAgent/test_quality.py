import pandas as pd
from agents.quality_agent import QualityAgent

df = pd.read_csv(
    "data/raw/sample.csv"
)

agent = QualityAgent()

report = agent.analyze_dataset(df)

print("\nQuality Report:\n")

for key, value in report.items():
    print(f"{key}: {value}")