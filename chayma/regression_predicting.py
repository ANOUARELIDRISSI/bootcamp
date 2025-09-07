import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

def create_trade_prediction_model(df_original, features_df):
    """"
    Create comprehensive trade prediction models
    """"
    try:
        print("🔧 Preparing data for trade prediction...")

        # Create year-country level data
        yearly_data = df_original.groupby(['country_or_area', 'year']).agg({
            'trade_usd': 'sum',
            'commodity': 'nunique',
            'category': 'nunique'
        }).reset_index()

        # Sort by country and year
        yearly_data = yearly_data.sort_values(['country_or_area', 'year'])

        # Create lag features
        yearly_data['trade_lag1'] = yearly_data.groupby('country_or_area')['trade_usd'].shift(1)
        yearly_data['trade_lag2'] = yearly_data.groupby('country_or_area')['trade_usd'].shift(2)
        yearly_data['trade_lag3'] = yearly_data.groupby('country_or_area')['trade_usd'].shift(3)

        # Create growth features
        yearly_data['trade_growth_1y'] = yearly_data.groupby('country_or_area')['trade_usd'].pct_change()
        yearly_data['trade_growth_2y'] = yearly_data.groupby('country_or_area')['trade_usd'].pct_change(periods=2)

        # Create moving averages
        yearly_data['trade_ma_3y'] = yearly_data.groupby('country_or_area')['trade_usd'].rolling(window=3).mean().reset_index(0, drop=True)

        # Add country cluster information
        country_cluster_map = features_df.set_index('country_or_area')['cluster'].to_dict()
        yearly_data['cluster'] = yearly_data['country_or_area'].map(country_cluster_map)

        # Remove rows with NaN (due to lag features)
        model_data = yearly_data.dropna()

        if len(model_data) > 200:  # Ensure sufficient data
            print(f"✅ Prepared {len(model_data)} samples for modeling")

            # Prepare features and target
            feature_cols = ['year', 'trade_lag1', 'trade_lag2', 'trade_lag3',
                           'trade_growth_1y', 'trade_ma_3y', 'commodity', 'category', 'cluster']

            X_pred = model_data[feature_cols].copy()
            y_pred = model_data['trade_usd']

            # Split data chronologically (last 20% for testing)
            split_idx = int(len(model_data) * 0.8)
            X_train, X_test = X_pred.iloc[:split_idx], X_pred.iloc[split_idx:]
            y_train, y_test = y_pred.iloc[:split_idx], y_pred.iloc[split_idx:]

            print(f"📊 Training samples: {len(X_train)}, Testing samples: {len(X_test)}")

            # Train Random Forest model
            rf_model = RandomForestRegressor(n_estimators=100, random_state=42,
                                           max_depth=15, min_samples_split=5)
            rf_model.fit(X_train, y_train)

            # Make predictions
            rf_predictions = rf_model.predict(X_test)

            # Train Linear Regression for comparison
            lr_model = LinearRegression()
            lr_model.fit(X_train, y_train)
            lr_predictions = lr_model.predict(X_test)

            # Calculate metrics
            rf_mae = mean_absolute_error(y_test, rf_predictions)
            rf_r2 = r2_score(y_test, rf_predictions)
            lr_mae = mean_absolute_error(y_test, lr_predictions)
            lr_r2 = r2_score(y_test, lr_predictions)

            print(f"Random Forest - MAE: ${rf_mae:,.0f}, R²: {rf_r2:.3f}")
            print(f"Linear Regression - MAE: ${lr_mae:,.0f}, R²: {lr_r2:.3f}")

            return rf_model, lr_model, X_test, y_test, rf_predictions, lr_predictions
        else:
            print("❌ Insufficient data for reliable modeling")
            return None, None, None, None, None, None
    except Exception as e:
        print(f"❌ Error in prediction modeling: {str(e)}")
        return None, None, None, None, None, None