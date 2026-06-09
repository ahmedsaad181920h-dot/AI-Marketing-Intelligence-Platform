from sklearn.cluster import KMeans
import pandas as pd

def create_customer_segments(df, n_clusters=4, features=None):
    """Applies K-Means clustering to segment customers based on specified features."""
    if df is None or df.empty:
        print("Error: DataFrame is empty or None.")
        return None

    if features is None:
        # Default features for segmentation, adjust based on actual data
        features = [col for col in df.columns if df[col].dtype in ["int64", "float64"] and col not in ["campaign_id"]]
        if not features:
            print("Error: No suitable numeric features found for segmentation.")
            return df

    try:
        X = df[features].fillna(df[features].mean())
        kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10) # n_init added for scikit-learn >= 1.2
        df["segment"] = kmeans.fit_predict(X)
        print(f"Customer segmentation completed with {n_clusters} clusters.")
        return df
    except Exception as e:
        print(f"Error during segmentation: {e}")
        return df

if __name__ == "__main__":
    # Example usage with dummy data
    data = {
        "customer_id": range(1, 101),
        "age": [25 + i % 40 for i in range(100)],
        "purchase_frequency": [1 + i % 5 for i in range(100)],
        "average_order_value": [50 + i % 100 for i in range(100)],
        "website_visits": [10 + i % 30 for i in range(100)],
        "last_purchase_days_ago": [1 + i % 60 for i in range(100)],
    }
    df_customers = pd.DataFrame(data)

    print("Original customer data sample:")
    print(df_customers.head())

    segmented_df = create_customer_segments(df_customers, n_clusters=3)

    if segmented_df is not None:
        print("\nSegmented customer data sample:")
        print(segmented_df.head())
        print("\nSegment distribution:")
        print(segmented_df["segment"].value_counts())
