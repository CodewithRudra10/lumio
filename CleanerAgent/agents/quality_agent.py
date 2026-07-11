import pandas as pd
from typing import Dict


class QualityAgent:
    """
    Analyzes dataset quality and detects issues.
    """

    def analyze_dataset(self, df: pd.DataFrame) -> Dict:
        report = {}

        # Missing values
        report["missing_values"] = {
            col: int(df[col].isnull().sum())
            for col in df.columns
        }

        # Missing percentages
        report["missing_percentages"] = {
            col: round(
                (df[col].isnull().sum() / len(df)) * 100,
                2
            )
            for col in df.columns
        }

        # Duplicate rows
        report["duplicate_rows"] = int(
            df.duplicated().sum()
        )

        # Outliers
        report["outliers"] = self.detect_outliers(df)

        # Quality score
        report["quality_score"] = self.calculate_quality_score(
            df,
            report
        )

        return report

    def detect_outliers(self, df: pd.DataFrame) -> Dict:
        outliers = {}

        numerical_columns = df.select_dtypes(
            include=["number"]
        ).columns

        for column in numerical_columns:
            q1 = df[column].quantile(0.25)
            q3 = df[column].quantile(0.75)

            iqr = q3 - q1

            lower = q1 - 1.5 * iqr
            upper = q3 + 1.5 * iqr

            count = int(
                (
                    (df[column] < lower)
                    | (df[column] > upper)
                ).sum()
            )

            outliers[column] = count

        return outliers

    def calculate_quality_score(
        self,
        df: pd.DataFrame,
        report: Dict
    ) -> float:

        score = 100

        total_missing = sum(
            report["missing_values"].values()
        )

        duplicates = report["duplicate_rows"]

        total_outliers = sum(
            report["outliers"].values()
        )

        score -= total_missing * 2
        score -= duplicates * 5
        score -= total_outliers * 2

        score = max(0, score)

        return round(score, 2)