from flask import Flask, render_template, jsonify, request, send_file
import pandas as pd
import numpy as np
import json
import joblib
import os
from io import BytesIO
import plotly.graph_objects as go
import plotly.express as px
from plotly.utils import PlotlyJSONEncoder
from clustering import load_results_for_streamlit

app = Flask(__name__)

# Configuration
app.config['SECRET_KEY'] = 'your-secret-key-here'

# Utility function to handle numpy/pandas serialization
def serialize_for_json(obj):
    """Convert numpy/pandas types to JSON serializable types"""
    if isinstance(obj, (np.integer, np.int64)):
        return int(obj)
    elif isinstance(obj, (np.floating, np.float64)):
        return float(obj)
    elif isinstance(obj, np.ndarray):
        return obj.tolist()
    elif isinstance(obj, pd.Series):
        return {k: serialize_for_json(v) for k, v in obj.items()}
    elif isinstance(obj, dict):
        return {k: serialize_for_json(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [serialize_for_json(item) for item in obj]
    else:
        return obj

# Global variables to store loaded data
clustering_results = None

def load_data():
    """Load clustering data"""
    global clustering_results
    try:
        clustering_results = load_results_for_streamlit()
        if clustering_results is None:
            print("Failed to load clustering results")
            return False
        print("Data loaded successfully!")
        return True
    except Exception as e:
        print(f"Error loading data: {e}")
        return False

def create_plotly_json(fig):
    """Convert plotly figure to JSON"""
    return json.dumps(fig, cls=PlotlyJSONEncoder)

@app.route('/')
def index():
    """Main dashboard page"""
    # Provide basic stats for the template
    stats = {
        'total_countries': 0,
        'total_trade_volume': 0,
        'num_clusters': 0,
        'clusters': []
    }
    
    if clustering_results is not None:
        clustered_data = clustering_results['clustered_data']
        unique_clusters = clustered_data['cluster_label'].unique()
        
        stats = {
            'total_countries': len(clustered_data),
            'total_trade_volume': clustered_data['trade_usd_sum'].sum(),
            'num_clusters': len(unique_clusters),
            'clusters': [{'name': cluster, 'count': len(clustered_data[clustered_data['cluster_label'] == cluster])} 
                        for cluster in unique_clusters]
        }
    
    return render_template('index.html', stats=stats)

@app.route('/api/cluster-distribution')
def cluster_distribution():
    """API endpoint for cluster distribution data"""
    if clustering_results is None:
        return jsonify({'error': 'Data not loaded'})
    
    clustered_data = clustering_results['clustered_data']
    distribution = clustered_data['cluster_label'].value_counts().to_dict()
    
    fig = px.bar(x=list(distribution.keys()), 
                 y=list(distribution.values()),
                 title="Countries Distribution by Cluster")
    fig.update_layout(xaxis_title="Cluster", yaxis_title="Number of Countries")
    
    return jsonify({
        'data': serialize_for_json(distribution),
        'plot': create_plotly_json(fig)
    })

@app.route('/api/cluster-characteristics/<cluster_name>')
def cluster_characteristics(cluster_name):
    """API endpoint for cluster characteristics"""
    if clustering_results is None:
        return jsonify({'error': 'Data not loaded'})
    
    cluster_centers = clustering_results['cluster_centers']
    cluster_data = cluster_centers[cluster_centers['cluster'] == cluster_name]
    
    if cluster_data.empty:
        return jsonify({'error': 'Cluster not found'})
    
    characteristics = cluster_data.iloc[0].to_dict()
    del characteristics['cluster']  # Remove cluster column
    
    return jsonify(serialize_for_json(characteristics))

@app.route('/api/feature-comparison/<feature_name>')
def feature_comparison(feature_name):
    """API endpoint for feature comparison across clusters"""
    if clustering_results is None:
        return jsonify({'error': 'Data not loaded'})
    
    cluster_centers = clustering_results['cluster_centers']
    
    if feature_name not in cluster_centers.columns:
        return jsonify({'error': 'Feature not found'})
    
    comparison_data = cluster_centers[['cluster', feature_name]]
    
    fig = px.bar(comparison_data, x='cluster', y=feature_name,
                 title=f'{feature_name} Comparison Across Clusters')
    
    return jsonify({
        'data': serialize_for_json(comparison_data.to_dict('records')),
        'plot': create_plotly_json(fig)
    })

@app.route('/api/countries/<cluster_name>')
def countries_in_cluster(cluster_name):
    """API endpoint to get countries in a specific cluster"""
    if clustering_results is None:
        return jsonify({'error': 'Data not loaded'})
    
    clustered_data = clustering_results['clustered_data']
    cluster_countries = clustered_data[clustered_data['cluster_label'] == cluster_name]
    
    countries = []
    for _, country in cluster_countries.iterrows():
        countries.append({
            'name': serialize_for_json(country['country_or_area']),
            'total_trade': serialize_for_json(country.get('trade_usd_sum', 0)),
            'avg_trade': serialize_for_json(country.get('avg_annual_trade', 0)),
            'volatility': serialize_for_json(country.get('trade_volatility', 0))
        })
    
    return jsonify(countries)

@app.route('/api/country-details/<country_name>')
def country_details(country_name):
    """API endpoint for country details"""
    if clustering_results is None:
        return jsonify({'error': 'Data not loaded'})
    
    clustered_data = clustering_results['clustered_data']
    country_data = clustered_data[clustered_data['country_or_area'] == country_name]
    
    if country_data.empty:
        return jsonify({'error': 'Country not found'})
    
    country_data = country_data.iloc[0]
    
    return jsonify({
        'name': serialize_for_json(country_data['country_or_area']),
        'cluster': serialize_for_json(country_data['cluster_label']),
        'total_trade': serialize_for_json(country_data.get('trade_usd_sum', 0)),
        'avg_annual_trade': serialize_for_json(country_data.get('avg_annual_trade', 0)),
        'trade_volatility': serialize_for_json(country_data.get('trade_volatility', 0)),
        'trade_consistency': serialize_for_json(country_data.get('trade_consistency', 0))
    })

@app.route('/api/country-vs-cluster/<country_name>')
def country_vs_cluster_comparison(country_name):
    """API endpoint for country vs cluster average comparison"""
    if clustering_results is None:
        return jsonify({'error': 'Data not loaded'})
    
    clustered_data = clustering_results['clustered_data']
    cluster_centers = clustering_results['cluster_centers']
    feature_names = clustering_results['feature_names']
    
    country_data = clustered_data[clustered_data['country_or_area'] == country_name]
    
    if country_data.empty:
        return jsonify({'error': 'Country not found'})
    
    country_data = country_data.iloc[0]
    cluster_name = country_data['cluster_label']
    
    current_cluster_center = cluster_centers[cluster_centers['cluster'] == cluster_name].iloc[0]
    
    comparison_data = []
    for feature in feature_names:
        if feature in country_data and feature in current_cluster_center:
            comparison_data.append({
                'Feature': feature,
                'Country': serialize_for_json(country_data[feature]),
                'Cluster_Average': serialize_for_json(current_cluster_center[feature])
            })
    
    if not comparison_data:
        return jsonify({'error': 'No comparable features found'})
    
    comparison_df = pd.DataFrame(comparison_data)
    
    # Melt for easier plotting
    melted_df = comparison_df.melt(id_vars=['Feature'], 
                                  value_vars=['Country', 'Cluster_Average'],
                                  var_name='Type', value_name='Value')
    
    fig = px.bar(melted_df, x='Feature', y='Value', color='Type',
                 barmode='group', title=f'{country_name} vs {cluster_name} Average')
    
    return jsonify({
        'plot': create_plotly_json(fig),
        'data': serialize_for_json(comparison_data)
    })

@app.route('/api/available-features')
def available_features():
    """API endpoint to get available features for comparison"""
    if clustering_results is None:
        return jsonify({'error': 'Data not loaded'})
    
    feature_names = clustering_results['feature_names']
    cluster_centers = clustering_results['cluster_centers']
    
    features_for_comparison = [f for f in feature_names if f in cluster_centers.columns and f != 'cluster']
    
    return jsonify(features_for_comparison)

@app.route('/api/search-country/<country_name>')
def search_country(country_name):
    """Search for a country and return its cluster information"""
    if clustering_results is None:
        return jsonify({'error': 'Data not loaded'})
    
    clustered_data = clustering_results['clustered_data']
    
    # Case insensitive search
    country_matches = clustered_data[
        clustered_data['country_or_area'].str.contains(country_name, case=False, na=False)
    ]
    
    if country_matches.empty:
        return jsonify({'error': f'No countries found matching "{country_name}"'})
    
    results = []
    for _, country in country_matches.iterrows():
        results.append({
            'name': serialize_for_json(country['country_or_area']),
            'cluster': serialize_for_json(country['cluster_label']),
            'total_trade': serialize_for_json(country.get('trade_usd_sum', 0)),
            'avg_annual_trade': serialize_for_json(country.get('avg_annual_trade', 0)),
            'trade_volatility': serialize_for_json(country.get('trade_volatility', 0))
        })
    
    return jsonify({
        'matches': len(results),
        'countries': results
    })

@app.route('/api/predict-trade/<country_name>')
def predict_trade(country_name):
    """Predict trade trends for a country based on cluster patterns"""
    if clustering_results is None:
        return jsonify({'error': 'Data not loaded'})
    
    clustered_data = clustering_results['clustered_data']
    country_data = clustered_data[clustered_data['country_or_area'] == country_name]
    
    if country_data.empty:
        return jsonify({'error': 'Country not found'})
    
    country_data = country_data.iloc[0]
    cluster_name = country_data['cluster_label']
    
    # Get cluster statistics for prediction
    cluster_data = clustered_data[clustered_data['cluster_label'] == cluster_name]
    
    predictions = {
        'country': serialize_for_json(country_name),
        'cluster': serialize_for_json(cluster_name),
        'current_trade': serialize_for_json(country_data.get('trade_usd_sum', 0)),
        'predicted_growth': serialize_for_json(cluster_data['trade_usd_sum'].mean() * 1.05),  # 5% growth estimate
        'confidence': serialize_for_json(min(0.95, country_data.get('trade_consistency', 0.7))),
        'risk_level': 'Low' if country_data.get('trade_volatility', 0) < 0.3 else 'Medium' if country_data.get('trade_volatility', 0) < 0.6 else 'High'
    }
    
    return jsonify(predictions)

@app.route('/api/business-analysis')
def business_analysis():
    """Get business analysis insights"""
    if clustering_results is None:
        return jsonify({'error': 'Data not loaded'})
    
    try:
        from business_analysis import analyze_clusters, create_cluster_profiles
        
        clustered_data = clustering_results['clustered_data']
        cluster_analysis = analyze_clusters(clustered_data)
        cluster_profiles = create_cluster_profiles(clustered_data)
        
        return jsonify({
            'analysis': serialize_for_json(cluster_analysis),
            'profiles': serialize_for_json(cluster_profiles)
        })
    except Exception as e:
        return jsonify({'error': f'Business analysis failed: {str(e)}'})

@app.route('/api/statistics')
def get_statistics():
    """Get general statistics about the trade data"""
    if clustering_results is None:
        return jsonify({'error': 'Data not loaded'})
    
    clustered_data = clustering_results['clustered_data']
    
    stats = {
        'total_countries': serialize_for_json(len(clustered_data)),
        'total_trade_volume': serialize_for_json(clustered_data['trade_usd_sum'].sum()),
        'average_trade_per_country': serialize_for_json(clustered_data['trade_usd_sum'].mean()),
        'clusters': {
            cluster: {
                'count': serialize_for_json(len(cluster_data)),
                'avg_trade': serialize_for_json(cluster_data['trade_usd_sum'].mean()),
                'total_trade': serialize_for_json(cluster_data['trade_usd_sum'].sum())
            }
            for cluster, cluster_data in clustered_data.groupby('cluster_label')
        }
    }
    
    return jsonify(stats)

@app.errorhandler(404)
def not_found_error(error):
    return render_template('error.html', error="Page not found"), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('error.html', error="Internal server error"), 500

if __name__ == '__main__':
    print("Loading data...")
    if load_data():
        print("Starting Flask application...")
        app.run(debug=True, host='0.0.0.0', port=5000)
    else:
        print("Failed to load data. Please run the clustering script first.")
