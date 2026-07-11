import pandas as pd
from agents.cleaning_agent import CleaningAgent

df = pd.read_csv("data/raw/sample.csv")

agent = CleaningAgent()

cleaned_df, log = agent.clean_dataset(df)

print("\nCleaning Log:")
print(log)

print("\nCleaned Data:")
print(cleaned_df)

agent.save_cleaned_dataset(
    cleaned_df,
    "data/cleaned/cleaned_sample.csv"
)

print("\nCleaned dataset saved successfully!")