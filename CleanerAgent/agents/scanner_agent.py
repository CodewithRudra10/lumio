import pandas as pd
from typing import Dict


class ScannerAgent:
    """
    Scans a dataset and returns metadata and statistics.
    """

    def scan_dataset(self, df: pd.DataFrame) -> Dict:
        """
        Analyze the dataset and return useful information.
        """

        report = {
            "rows": len(df),
            "columns": len(df.columns),
            "column_names": list(df.columns),
            "data_types": {},
            "numerical_columns": [],
            "categorical_columns": [],
            "missing_values": {},
            "duplicate_rows": int(df.duplicated().sum()),
            "memory_usage_mb": round(
                df.memory_usage(deep=True).sum() / (1024 * 1024),
                2
            )
        }

        # Data types
        report["data_types"] = {
            col: str(dtype)
            for col, dtype in df.dtypes.items()
        }

        # Numerical columns
        report["numerical_columns"] = (
            df.select_dtypes(
                include=["number"]
            ).columns.tolist()
        )

        # Categorical columns
        report["categorical_columns"] = (
            df.select_dtypes(
                include=["object"]
            ).columns.tolist()
        )

        # Missing values
        report["missing_values"] = {
            col: int(df[col].isnull().sum())
            for col in df.columns
        }

        return report