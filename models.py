"""
Machine learning models module
"""
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor
import warnings
warnings.filterwarnings('ignore')

class AirQualityModel:
    def __init__(self):
        self.models = {}
        self.results = {}

    def prepare_data(self, df, target_col='AQI_Composite', test_size=0.2):
        numerical_cols = df.select_dtypes(include=[np.number]).columns
        feature_cols = [col for col in numerical_cols if col != target_col]

        X = df[feature_cols].copy()
        y = df[target_col].copy()

        valid_mask = ~y.isna()
        X = X[valid_mask]
        y = y[valid_mask]

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=42
        )

        print(f"Train shape: {X_train.shape}, Test shape: {X_test.shape}")
        return X_train, X_test, y_train, y_test, feature_cols

    def initialize_models(self):
        self.models = {
            'Linear Regression': LinearRegression(),
            'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42),
            'XGBoost': XGBRegressor(n_estimators=100, random_state=42, verbosity=0)
        }
        return self.models
    
    def train_and_evaluate(self, X_train, X_test, y_train, y_test):
        results = {}

        for name, model in self.models.items():
            print(f"Training {name}...")

            model.fit(X_train, y_train)
            y_pred = model.predict(X_test)

            mse = mean_squared_error(y_test, y_pred)
            rmse = np.sqrt(mse)
            r2 = r2_score(y_test, y_pred)

            results[name] = {
                'model': model,
                'R2': r2,
                'predictions': y_pred
            }

            print(f"  RMSE: {rmse:.4f}, R²: {r2:.4f}")

        # Find best model
        best_model_name = max(results, key=lambda x: results[x]['R2'])
        print(f"\nBest Model: {best_model_name} (R²: {results[best_model_name]['R2']:.4f})")

        self.results = results
        return results

if __name__ == "__main__":
    model = AirQualityModel()
    print("Model class created successfully!")
