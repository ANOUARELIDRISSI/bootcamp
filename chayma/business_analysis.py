import pandas as pd
import numpy as np
import pickle

# =========================
# SECTION : BUSINESS ANALYTICS (Parties 6 à 9)
# =========================

def analyze_clusters(df, cluster_col='cluster'):
    cluster_counts = df[cluster_col].value_counts().sort_index()
    numeric_cols = ['trade_usd_sum', 'avg_annual_trade', 'trade_volatility',
                   'commodity_diversity', 'trade_balance_ratio', 'avg_growth_rate']
    cluster_stats = df.groupby(cluster_col)[numeric_cols].agg(['mean', 'std']).round(2)
    return cluster_stats

def create_cluster_profiles(df):
    profiles = {}
    for cluster_id in sorted(df['cluster'].unique()):
        cluster_data = df[df['cluster'] == cluster_id]
        avg_trade = cluster_data['trade_usd_sum'].mean()
        avg_volatility = cluster_data['trade_volatility'].mean()
        avg_diversity = cluster_data['commodity_diversity'].mean()
        avg_balance_ratio = cluster_data['trade_balance_ratio'].mean()
        avg_growth = cluster_data['avg_growth_rate'].mean()
        if avg_trade > df['trade_usd_sum'].quantile(0.8):
            size_label = "Major"
        elif avg_trade > df['trade_usd_sum'].quantile(0.6):
            size_label = "Large"
        elif avg_trade > df['trade_usd_sum'].quantile(0.4):
            size_label = "Medium"
        else:
            size_label = "Small"
        if avg_volatility > df['trade_volatility'].quantile(0.7):
            stability_label = "High-Volatility"
        elif avg_volatility > df['trade_volatility'].quantile(0.3):
            stability_label = "Moderate-Volatility"
        else:
            stability_label = "Stable"
        if avg_diversity > df['commodity_diversity'].quantile(0.7):
            diversity_label = "Highly-Diversified"
        elif avg_diversity > df['commodity_diversity'].quantile(0.3):
            diversity_label = "Moderately-Diversified"
        else:
            diversity_label = "Specialized"
        profile_name = f"{size_label} {stability_label} {diversity_label} Traders"
        if "Major" in profile_name and "Stable" in profile_name:
            recommendation = "🎯 Prime market entry targets with established trade infrastructure"
        elif "High-Volatility" in profile_name:
            recommendation = "⚠️ High-risk, high-reward markets requiring careful timing"
        elif "Specialized" in profile_name:
            recommendation = "🔍 Niche markets with specific commodity focus opportunities"
        elif "Small" in profile_name and "Stable" in profile_name:
            recommendation = "🌱 Emerging markets with growth potential"
        else:
            recommendation = "📊 Balanced markets suitable for diversified strategies"
        profiles[cluster_id] = {
            'name': profile_name,
            'description': recommendation,
            'avg_trade_volume': avg_trade,
            'volatility_score': avg_volatility,
            'diversity_index': avg_diversity,
            'trade_balance_ratio': avg_balance_ratio,
            'growth_rate': avg_growth,
            'country_count': len(cluster_data)
        }
    return profiles

def create_business_summary(df, profiles):
    total_countries = len(df)
    total_trade_volume = df['trade_usd_sum'].sum()
    avg_growth_rate = df['avg_growth_rate'].mean()
    print(f"Countries Analyzed: {total_countries}")
    print(f"Total Trade Volume: ${total_trade_volume:,.0f}")
    print(f"Average Growth Rate: {avg_growth_rate:.2%}")
    # Additional business analysis code can be added here
