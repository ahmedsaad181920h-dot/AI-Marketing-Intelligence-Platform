import os
import pandas as pd
from analytics.data_processor import load_data, clean_data, calculate_kpis
from ai_insights.segmentation_model import create_customer_segments
from reporting.report_generator import generate_summary_report, generate_kpi_report

def main():
    print("Starting AI Marketing Intelligence Platform...")

    # Define paths
    data_dir = "data"
    reports_dir = "reports"
    os.makedirs(reports_dir, exist_ok=True)

    sample_data_path = os.path.join(data_dir, "sample_marketing_data.csv")

    # 1. Data Processing
    print("\n--- Data Processing ---")
    df = load_data(sample_data_path)
    if df is not None:
        cleaned_df = clean_data(df)
        kpi_df = calculate_kpis(cleaned_df)

        print("\nProcessed Data Sample:")
        print(kpi_df.head())

        # 2. AI Insights (Segmentation)
        print("\n--- AI Insights (Customer Segmentation) ---")
        # Assuming kpi_df has relevant numeric columns for segmentation
        segmented_df = create_customer_segments(kpi_df, n_clusters=3)
        if segmented_df is not None:
            print("\nSegmented Data Sample:")
            print(segmented_df.head())
            print("\nSegment Distribution:")
            print(segmented_df["segment"].value_counts())

        # 3. Reporting
        print("\n--- Reporting ---")
        generate_summary_report(kpi_df, os.path.join(reports_dir, "marketing_summary.csv"))
        generate_kpi_report(kpi_df, ["ROAS", "conversion_rate"], os.path.join(reports_dir, "marketing_kpis.csv"))

    print("\nAI Marketing Intelligence Platform finished.")

if __name__ == "__main__":
    main()
