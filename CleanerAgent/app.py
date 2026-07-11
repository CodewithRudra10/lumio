import streamlit as st
import pandas as pd
import os

from agents.scanner_agent import ScannerAgent
from agents.quality_agent import QualityAgent
from agents.cleaning_agent import CleaningAgent
from agents.report_agent import ReportAgent
from agents.recommendation_agent import RecommendationAgent


st.set_page_config(
    page_title="Lumio",
    page_icon="✨",
    layout="wide"
)

st.title("✨ Lumio")
st.subheader("AI-Powered Data Cleaning & Quality Assessment Agent")

uploaded_file = st.file_uploader(
    "Upload your CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.success("Dataset uploaded successfully!")

    st.subheader("📄 Dataset Preview")
    st.dataframe(df.head())

    scanner = ScannerAgent()
    quality = QualityAgent()
    cleaner = CleaningAgent()
    recommender = RecommendationAgent()
    reporter = ReportAgent()

    with st.spinner("Analyzing dataset..."):

        scanner_report = scanner.scan_dataset(df)
        quality_report = quality.analyze_dataset(df)

        cleaned_df, cleaning_log = (
            cleaner.clean_dataset(df)
        )

        recommendations = (
            recommender.get_recommendations(
                scanner_report,
                quality_report,
                cleaning_log
            )
        )

        report = reporter.generate_report(
            scanner_report,
            quality_report,
            cleaning_log
        )

    st.subheader("📊 Dataset Statistics")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Rows",
        scanner_report["rows"]
    )

    col2.metric(
        "Columns",
        scanner_report["columns"]
    )

    col3.metric(
        "Quality Score",
        quality_report["quality_score"]
    )

    st.subheader("⚠ Missing Values")

    st.json(
        quality_report["missing_values"]
    )

    st.subheader("📌 Recommendations")

    if isinstance(recommendations, list):
        for item in recommendations:
            st.write("✅", item)
    else:
        st.write(recommendations)

    st.subheader("🧹 Cleaned Dataset")

    st.dataframe(cleaned_df)

    csv = cleaned_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="⬇ Download Cleaned CSV",
        data=csv,
        file_name="cleaned_data.csv",
        mime="text/csv"
    )

    st.download_button(
        label="⬇ Download Report",
        data=report,
        file_name="report.md",
        mime="text/markdown"
    )

    st.success("Analysis completed successfully!")