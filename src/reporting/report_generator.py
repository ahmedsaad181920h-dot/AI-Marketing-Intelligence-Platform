import pandas as pd

def generate_summary_report(df, report_name="summary_report.csv"):
    """Generates a summary report from processed data."""
    if df is None or df.empty:
        print("Error: DataFrame is empty or None.")
        return

    summary = df.describe()
    summary.to_csv(report_name)
    print(f"Summary report generated and saved to {report_name}")

def generate_kpi_report(df, kpis, report_name="kpi_report.csv"):
    """Generates a report for specific KPIs."""
    if df is None or df.empty:
        print("Error: DataFrame is empty or None.")
        return

    if not all(kpi in df.columns for kpi in kpis):
        print(f"Error: Not all specified KPIs ({kpis}) found in DataFrame columns.")
        return

    kpi_data = df[kpis]
    kpi_data.to_csv(report_name, index=False)
    print(f"KPI report generated and saved to {report_name}")

if __name__ == "__main__":
    # Example usage with dummy data
    data = {
        "date": pd.to_datetime(["2023-01-01", "2023-01-01", "2023-01-02", "2023-01-02"]),
        "campaign_id": ["C001", "C002", "C001", "C002"],
        "spend": [100, 150, 120, 180],
        "revenue": [200, 300, 250, 350],
        "visits": [1000, 1200, 1100, 1300],
        "conversions": [50, 60, 55, 65],
        "ROAS": [2.0, 2.0, 2.08, 1.94],
        "conversion_rate": [0.05, 0.05, 0.05, 0.05],
    }
    df_sample = pd.DataFrame(data)

    print("Generating summary report...")
    generate_summary_report(df_sample, "../../reports/daily_summary.csv")

    print("\nGenerating KPI report...")
    generate_kpi_report(df_sample, ["ROAS", "conversion_rate"], "../../reports/daily_kpis.csv")
