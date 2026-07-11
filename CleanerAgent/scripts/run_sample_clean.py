"""Example script to clean a sample CSV file."""

from pathlib import Path

import pandas as pd

from agents.cleaning_agent import CleaningAgent


def main() -> None:
    try:
        input_path = Path("data/raw/sample.csv")
        output_path = Path("data/cleaned/cleaned_sample.csv")
        output_path.parent.mkdir(parents=True, exist_ok=True)

        df = pd.read_csv(input_path)
        agent = CleaningAgent()
        cleaned_df = agent.clean_data(df)

        print("Cleaning log:")
        for entry in agent.cleaning_log:
            print(f"- {entry}")

        print("\nCleaned dataframe:")
        print(cleaned_df)

        cleaned_df.to_csv(output_path, index=False)
        print(f"\nSaved cleaned data to {output_path}")
    except FileNotFoundError:
        print(f"Input file not found: {input_path}")
    except Exception as exc:
        print(f"An error occurred: {exc}")


if __name__ == "__main__":
    main()
