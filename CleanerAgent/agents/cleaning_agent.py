import os
import pandas as pd
from typing import Dict, Tuple


class CleaningAgent:
    """
    Cleans datasets and returns:
    1. Cleaned DataFrame
    2. Cleaning Log
    """

    def __init__(self):
        self.reset_log()

    def reset_log(self):
        self.cleaning_log = {
            "duplicates_removed": 0,
            "missing_values_filled": {},
            "datatype_changes": {},
            "text_columns_cleaned": [],
            "columns_standardized": []
        }

    def clean_dataset(self, df: pd.DataFrame) -> Tuple[pd.DataFrame, Dict]:
        """
        Main cleaning pipeline.
        """
        self.reset_log()

        cleaned_df = df.copy()

        cleaned_df = self.standardize_column_names(cleaned_df)
        cleaned_df = self.remove_duplicates(cleaned_df)
        cleaned_df = self.handle_missing_values(cleaned_df)
        cleaned_df = self.clean_text_columns(cleaned_df)
        cleaned_df = self.convert_dates(cleaned_df)

        return cleaned_df, self.cleaning_log

    def standardize_column_names(self, df: pd.DataFrame) -> pd.DataFrame:
        original_columns = list(df.columns)

        df.columns = (
            df.columns.astype(str)
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
        )

        self.cleaning_log["columns_standardized"] = [
            f"{old} -> {new}"
            for old, new in zip(original_columns, df.columns)
            if old != new
        ]

        return df

    def remove_duplicates(self, df: pd.DataFrame) -> pd.DataFrame:
        initial_rows = len(df)

        df = df.drop_duplicates()

        self.cleaning_log["duplicates_removed"] = (
            initial_rows - len(df)
        )

        return df

    def handle_missing_values(self, df: pd.DataFrame) -> pd.DataFrame:
        for column in df.columns:

            missing_count = int(df[column].isnull().sum())

            if missing_count == 0:
                continue

            if pd.api.types.is_numeric_dtype(df[column]):
                median_value = df[column].median()

                if pd.isna(median_value):
                    median_value = 0

                df[column] = df[column].fillna(median_value)

                self.cleaning_log["missing_values_filled"][column] = {
                    "method": "median",
                    "filled_count": missing_count
                }

            else:
                mode = df[column].mode()

                fill_value = (
                    mode.iloc[0]
                    if not mode.empty
                    else "Unknown"
                )

                df[column] = df[column].fillna(fill_value)

                self.cleaning_log["missing_values_filled"][column] = {
                    "method": "mode",
                    "filled_count": missing_count
                }

        return df

    def clean_text_columns(self, df: pd.DataFrame) -> pd.DataFrame:
        text_columns = df.select_dtypes(
            include=["object"]
        ).columns

        for column in text_columns:

            df[column] = (
                df[column]
                .fillna("")
                .astype(str)
                .str.strip()
            )

            self.cleaning_log["text_columns_cleaned"].append(
                column
            )

        return df

    def convert_dates(self, df: pd.DataFrame) -> pd.DataFrame:
        object_columns = df.select_dtypes(
            include=["object"]
        ).columns

        for column in object_columns:
            try:
                converted = pd.to_datetime(
                    df[column],
                    errors="coerce"
                )

                valid_dates = converted.notna().sum()

                if valid_dates >= len(df) * 0.7:
                    df[column] = converted

                    self.cleaning_log["datatype_changes"][
                        column
                    ] = "object -> datetime"

            except Exception:
                pass

        return df

    def save_cleaned_dataset(
        self,
        df: pd.DataFrame,
        output_path: str
    ) -> None:
        os.makedirs(
            os.path.dirname(output_path),
            exist_ok=True
        )

        df.to_csv(output_path, index=False)