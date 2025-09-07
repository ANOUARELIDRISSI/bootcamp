import pandas as pd
import numpy as np
import os
import json
import joblib
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

def create_sample_data():
    """Create sample data for testing the dashboard"""
    
    # Create sample countries and trade data
    countries = [
        'France', 'Germany', 'United States', 'China', 'Japan', 'United Kingdom',
        'Italy', 'Brazil', 'India', 'Canada', 'Australia', 'Spain', 'Netherlands',
        'South Korea', 'Mexico', 'Indonesia', 'Switzerland', 'Belgium', 'Sweden',
        'Turkey', 'Nigeria', 'Argentina', 'Egypt', 'Morocco', 'Algeria'
    ]
    
    np.random.seed(42)  # For reproducible results
    
    # Generate sample features
    data = []
    for country in countries:
        trade_sum = np.random.lognormal(15, 2)  # Log-normal distribution for trade
        avg_trade = trade_sum / np.random.uniform(5, 15)  # Years of data
        volatility = np.random.uniform(0.1, 0.8)
        consistency = np.random.uniform(0.3, 0.9)
        avg_weight = np.random.lognormal(10, 1)
        weight_volatility = np.random.uniform(0.1, 0.6)
        trade_balance = np.random.uniform(-0.5, 0.5)
        
        data.append({
            'country_or_area': country,
            'trade_usd_sum': trade_sum,
            'avg_annual_trade': avg_trade,
            'trade_volatility': volatility,
            'trade_consistency': consistency,
            'avg_weight': avg_weight,
            'weight_volatility': weight_volatility,
            'trade_balance_ratio': trade_balance
        })
    
    df = pd.DataFrame(data)
    
    # Perform clustering
    feature_cols = ['trade_usd_sum', 'avg_annual_trade', 'trade_volatility', 
                   'trade_consistency', 'avg_weight', 'weight_volatility', 'trade_balance_ratio']
    
    X = df[feature_cols].values
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    kmeans = KMeans(n_clusters=3, random_state=42)
    clusters = kmeans.fit_predict(X_scaled)
    
    df['cluster'] = clusters
    df['cluster_label'] = df['cluster'].map({0: 'Cluster_1', 1: 'Cluster_2', 2: 'Cluster_3'})
    
    # Create cluster centers
    cluster_centers = pd.DataFrame(
        scaler.inverse_transform(kmeans.cluster_centers_),
        columns=feature_cols
    )
    cluster_centers['cluster'] = ['Cluster_1', 'Cluster_2', 'Cluster_3']
    
    return df, kmeans, scaler, feature_cols, cluster_centers

def save_sample_results():
    """Save sample results for testing"""
    print("Creating sample data for testing...")
    
    df, kmeans, scaler, feature_names, cluster_centers = create_sample_data()
    
    # Create directory
    os.makedirs('streamlit_data', exist_ok=True)
    
    # Save results
    df.to_csv('streamlit_data/clustering_results.csv', index=False)
    joblib.dump(kmeans, 'streamlit_data/kmeans_model.pkl')
    joblib.dump(scaler, 'streamlit_data/scaler.pkl')
    
    with open('streamlit_data/feature_names.json', 'w') as f:
        json.dump(feature_names, f)
    
    cluster_centers.to_csv('streamlit_data/cluster_centers.csv', index=False)
    
    print("Sample data created successfully!")
    print(f"Created {len(df)} countries with {len(feature_names)} features")
    print(f"Clusters: {df['cluster_label'].value_counts().to_dict()}")

if __name__ == "__main__":
    save_sample_results()
