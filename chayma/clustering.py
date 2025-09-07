import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, calinski_harabasz_score
import joblib
from datetime import datetime
import json
import os

# =========================
# SECTION : CLUSTERING (Parties 1 à 5)
# =========================

# Global variable to store data
df = None

def load_data():
    """Load the CSV data"""
    global df
    if df is None:
        df = pd.read_csv('commodity_trade_statistics_data.csv')
    return df

# Nettoyage des données
def clean_data(df):
    df = df.copy()
    df = df.replace([np.inf, -np.inf], np.nan)
    
    # Fill with median only for numeric columns
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].median())
    
    return df

# Feature engineering - Create the features needed for clustering
def feature_engineering(df):
    df = df.copy()
    
    # First, let's aggregate the data by country and year
    country_year_stats = df.groupby(['country_or_area', 'year']).agg({
        'trade_usd': 'sum',
        'weight_kg': 'sum'
    }).reset_index()
    
    # Now create features for each country
    country_features = country_year_stats.groupby('country_or_area').agg({
        'trade_usd': ['sum', 'mean', 'std', 'count'],
        'weight_kg': ['mean', 'std']
    }).reset_index()
    
    # Flatten the multi-index columns
    country_features.columns = ['country_or_area', 
                               'trade_usd_sum', 'avg_annual_trade', 'trade_volatility', 'trade_consistency',
                               'avg_weight', 'weight_volatility']
    
    # Handle NaN values
    country_features = country_features.replace([np.inf, -np.inf], np.nan)
    numeric_cols = country_features.select_dtypes(include=[np.number]).columns
    country_features[numeric_cols] = country_features[numeric_cols].fillna(country_features[numeric_cols].median())
    
    # Add additional features
    country_features['trade_balance_ratio'] = country_features['trade_usd_sum'] / country_features['avg_annual_trade'].replace(0, np.nan)
    country_features['trade_balance_ratio'] = country_features['trade_balance_ratio'].fillna(0)
    
    return country_features

# Préparation des données pour le clustering
def prepare_clustering_data(df):
    # Use only the features we actually have
    clustering_features = [
        'trade_usd_sum', 'avg_annual_trade', 'trade_volatility', 'trade_consistency',
        'avg_weight', 'weight_volatility', 'trade_balance_ratio'
    ]
    
    available_features = [f for f in clustering_features if f in df.columns]
    
    if not available_features:
        raise ValueError("No clustering features found in the dataframe")
    
    X = df[available_features].copy()
    X = X.replace([np.inf, -np.inf], np.nan)
    
    # Fill NaN values with column medians
    for col in X.columns:
        X[col] = X[col].fillna(X[col].median())
    
    # Remove columns with zero variance
    variance_filter = X.var() > 1e-6
    X = X.loc[:, variance_filter]
    
    if X.shape[1] == 0:
        raise ValueError("All features were removed due to zero variance")
    
    return X, list(X.columns)

# Optimisation du nombre de clusters
def find_optimal_clusters(X, max_k=10):
    # Vérification de l'entrée
    if X is None or X.shape[0] == 0 or X.shape[1] == 0:
        raise ValueError("Input data X for clustering is empty or has no features.")
    
    inertias, silhouette_scores, calinski_scores = [], [], []
    K_range = range(2, max_k + 1)
    
    for k in K_range:
        try:
            kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
            labels = kmeans.fit_predict(X)
            inertias.append(kmeans.inertia_)
            
            if len(set(labels)) > 1:  # Need at least 2 clusters for silhouette score
                try:
                    silhouette_scores.append(silhouette_score(X, labels))
                    calinski_scores.append(calinski_harabasz_score(X, labels))
                except:
                    silhouette_scores.append(0)
                    calinski_scores.append(0)
            else:
                silhouette_scores.append(0)
                calinski_scores.append(0)
        except Exception as e:
            print(f"Error with k={k}: {e}")
            inertias.append(0)
            silhouette_scores.append(0)
            calinski_scores.append(0)
    
    return K_range, inertias, silhouette_scores, calinski_scores

# Visualisation des scores
def plot_clustering_scores(K_range, inertias, silhouette_scores, calinski_scores):
    plt.figure(figsize=(15, 5))
    
    plt.subplot(1, 3, 1)
    plt.plot(K_range, inertias, marker='o')
    plt.title('Inertie par rapport au nombre de clusters')
    plt.xlabel('Nombre de clusters')
    plt.ylabel('Inertie')
    
    plt.subplot(1, 3, 2)
    plt.plot(K_range, silhouette_scores, marker='o')
    plt.title('Score de silhouette par rapport au nombre de clusters')
    plt.xlabel('Nombre de clusters')
    plt.ylabel('Score de silhouette')
    
    plt.subplot(1, 3, 3)
    plt.plot(K_range, calinski_scores, marker='o')
    plt.title('Score de Calinski-Harabasz par rapport au nombre de clusters')
    plt.xlabel('Nombre de clusters')
    plt.ylabel('Score de Calinski-Harabasz')
    
    plt.tight_layout()
    plt.savefig('clustering_scores.png')  # Save the plot for later use
    plt.close()  # Close the plot to avoid display issues in Streamlit

# Entraînement du modèle KMeans
def run_clustering(features_df, optimal_k=3):
    X_cluster, feature_names = prepare_clustering_data(features_df)
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X_cluster)
    kmeans_final = KMeans(n_clusters=optimal_k, random_state=42, n_init=20)
    cluster_labels = kmeans_final.fit_predict(X_scaled)
    features_df['cluster'] = cluster_labels
    features_df['cluster_label'] = features_df['cluster'].map(
        {i: f'Cluster_{i+1}' for i in range(optimal_k)}
    )
    return features_df, kmeans_final, scaler, feature_names, X_scaled

# Analyse des clusters
def analyze_clusters(features_df, cluster_model, scaler, feature_names):
    cluster_centers = cluster_model.cluster_centers_
    cluster_centers_scaled = scaler.inverse_transform(cluster_centers)
    centers_df = pd.DataFrame(cluster_centers_scaled, columns=feature_names)
    centers_df['cluster'] = [f'Cluster_{i+1}' for i in range(len(centers_df))]
    return centers_df

# Sauvegarde des résultats pour Streamlit
def save_results_for_streamlit(features_df, kmeans_model, scaler, feature_names, centers_df):
    # Create directory if it doesn't exist
    os.makedirs('streamlit_data', exist_ok=True)
    
    # Save the clustered data
    features_df.to_csv('streamlit_data/clustering_results.csv', index=False)
    
    # Save the model
    joblib.dump(kmeans_model, 'streamlit_data/kmeans_model.pkl')
    
    # Save the scaler
    joblib.dump(scaler, 'streamlit_data/scaler.pkl')
    
    # Save feature names
    with open('streamlit_data/feature_names.json', 'w') as f:
        json.dump(feature_names, f)
    
    # Save cluster centers
    centers_df.to_csv('streamlit_data/cluster_centers.csv', index=False)
    
    print("All results saved to 'streamlit_data' directory for Streamlit app")

# Chargement des résultats pour Streamlit
def load_results_for_streamlit():
    results = {}
    
    try:
        results['clustered_data'] = pd.read_csv('streamlit_data/clustering_results.csv')
        results['kmeans_model'] = joblib.load('streamlit_data/kmeans_model.pkl')
        results['scaler'] = joblib.load('streamlit_data/scaler.pkl')
        
        with open('streamlit_data/feature_names.json', 'r') as f:
            results['feature_names'] = json.load(f)
            
        results['cluster_centers'] = pd.read_csv('streamlit_data/cluster_centers.csv')
        
        print("All results loaded successfully")
        return results
        
    except FileNotFoundError as e:
        print(f"Error loading files: {e}")
        print("Please run the clustering script first to generate the required files")
        return None

# Exemple d'utilisation pour script classique
if __name__ == "__main__":
    print("Step 1: Loading and cleaning data...")
    df = load_data()  # Load data here
    df_cleaned = clean_data(df)
    
    print("Step 2: Feature engineering...")
    features_df = feature_engineering(df_cleaned)
    print(f"Created features dataframe with shape: {features_df.shape}")
    print(f"Available columns: {list(features_df.columns)}")
    
    print("Step 3: Preparing data for clustering...")
    try:
        X_cluster, feature_names = prepare_clustering_data(features_df)
        print(f"Prepared clustering data with shape: {X_cluster.shape}")
        print(f"Features used: {feature_names}")
        
        print("Step 4: Finding optimal number of clusters...")
        K_range, inertias, silhouette_scores, calinski_scores = find_optimal_clusters(X_cluster, max_k=8)
        
        print("Step 5: Plotting clustering scores...")
        plot_clustering_scores(K_range, inertias, silhouette_scores, calinski_scores)
        
        # Forcer le nombre de clusters à 4
        optimal_k = 4
        print(f"Nombre de clusters forcé à : {optimal_k}")
        
        print("Step 6: Running final clustering...")
        features_df, kmeans_final, scaler, feature_names, X_scaled = run_clustering(features_df, optimal_k=optimal_k)
        
        print("Step 7: Analyzing clusters...")
        centers_df = analyze_clusters(features_df, kmeans_final, scaler, feature_names)
        
        print("Step 8: Saving results for Streamlit...")
        save_results_for_streamlit(features_df, kmeans_final, scaler, feature_names, centers_df)
        
        print("Clustering process completed successfully!")
        print(f"Countries clustered into {optimal_k} groups")
        
    except Exception as e:
        print(f"Error during clustering process: {e}")
        print("Please check your data and try again.")