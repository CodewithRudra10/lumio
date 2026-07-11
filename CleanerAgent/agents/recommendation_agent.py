class RecommendationAgent:
    def get_recommendations(
        self,
        scanner_report,
        quality_report,
        cleaning_log
    ):
        recommendations = []

        if quality_report["duplicate_rows"] > 0:
            recommendations.append(
                f"Remove {quality_report['duplicate_rows']} duplicate rows."
            )

        for col, count in quality_report["missing_values"].items():
            if count > 0:
                recommendations.append(
                    f"Handle {count} missing values in '{col}'."
                )

        for col, count in quality_report["outliers"].items():
            if count > 0:
                recommendations.append(
                    f"Investigate {count} outliers in '{col}'."
                )

        if quality_report["quality_score"] < 80:
            recommendations.append(
                "Dataset quality is below 80. Additional preprocessing is recommended."
            )

        if not recommendations:
            recommendations.append(
                "Dataset looks clean and ready for analysis."
            )

        return recommendations