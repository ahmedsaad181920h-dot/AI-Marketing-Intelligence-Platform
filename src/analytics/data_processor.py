import pandas as pd

def load_data(filepath):
    """Loads data from a specified CSV file."""
    try:
        df = pd.read_csv(filepath)
        print(f"Data loaded successfully from {filepath}")
        return df
    except FileNotFoundError:
        print(f"Error: File not found at {filepath}")
        return None

def clean_data(df):
    """Performs basic data cleaning (e.g., handling missing values)."""
    if df is not None:
        df = df.dropna()
        print("Data cleaned: missing values dropped.")
    return df

def calculate_kpis(df):
    """Calculates sample marketing KPIs (e.g., ROAS, Conversion Rate)."""
    if df is not None:
        # Example KPIs - replace with actual marketing KPI calculations
        if 'spend' in df.columns and 'revenue' in df.columns:
            df['ROAS'] = df['revenue'] / df['spend']
        if 'visits' in df.columns and 'conversions' in df.columns:
            df['conversion_rate'] = df['conversions'] / df['visits']
        print("KPIs calculated.")
    return df

if __name__ == "__main__":
    # Example usage
    sample_data_path = '../../data/sample_marketing_data.csv'
    data = load_data(sample_data_path)
    if data is not None:
        cleaned_data = clean_data(data)
        kpi_data = calculate_kpis(cleaned_data)
        print("\nSample of processed data with KPIs:")
        print(kpi_data.head())
