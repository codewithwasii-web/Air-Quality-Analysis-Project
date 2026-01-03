"""
Data preprocessing and cleaning module
"""
import pandas as pd
import numpy as np
from sklearn.impute import KNNImputer
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')

class DataPreprocessor:
    def __init__(self):
        self.scaler = None
        self.imputer = None

    def clean_data(self, df):
        df_clean = df.copy()

        # Handle date and time
        if 'Date' in df_clean.columns and 'Time' in df_clean.columns:
            df_clean['DateTime'] = pd.to_datetime(
                df_clean['Date'].astype(str) + ' ' + df_clean['Time'].astype(str),
                errors='coerce'
            )
            df_clean = df_clean.drop(['Date', 'Time'], axis=1, errors='ignore')

        # Replace placeholder values
        df_clean = df_clean.replace(-200, np.nan)

        # Remove duplicates
        initial_shape = df_clean.shape
        df_clean = df_clean.drop_duplicates()
        removed = initial_shape[0] - df_clean.shape[0]
        print(f"Removed {removed} duplicate rows")

        # Handle outliers
        numerical_cols = df_clean.select_dtypes(include=[np.number]).columns
        for col in numerical_cols:
            if col != 'DateTime':
                Q1 = df_clean[col].quantile(0.25)
                Q3 = df_clean[col].quantile(0.75)
                IQR = Q3 - Q1
                lower_bound = Q1 - 1.5 * IQR
                upper_bound = Q3 + 1.5 * IQR

                df_clean[col] = np.where(df_clean[col] < lower_bound, lower_bound, df_clean[col])
                df_clean[col] = np.where(df_clean[col] > upper_bound, upper_bound, df_clean[col])

        return df_clean
    
    def impute_missing_values(self, df, method='knn'):
        df_imputed = df.copy()
        numerical_cols = df_imputed.select_dtypes(include=[np.number]).columns

        if method == 'knn':
            imputer = KNNImputer(n_neighbors=5)
            df_imputed[numerical_cols] = imputer.fit_transform(df_imputed[numerical_cols])
            self.imputer = imputer

        print(f"Missing values imputed using {method} method")
        return df_imputed
    
    def engineer_features(self, df):
        df_featured = df.copy()

        if 'DateTime' in df_featured.columns:
            df_featured['Hour'] = df_featured['DateTime'].dt.hour
            df_featured['DayOfWeek'] = df_featured['DateTime'].dt.dayofweek
            df_featured['Month'] = df_featured['DateTime'].dt.month
            df_featured['Season'] = df_featured['Month'] % 12 // 3 + 1
            df_featured['IsWeekend'] = df_featured['DayOfWeek'].isin([5, 6]).astype(int)

        # Create AQI
        if all(col in df_featured.columns for col in ['CO(GT)', 'NO2(GT)', 'C6H6(GT)']):
            df_featured['AQI_Composite'] = (
                df_featured['CO(GT)'].fillna(0) * 0.4 +
                df_featured['NO2(GT)'].fillna(0) * 0.3 +
                df_featured['C6H6(GT)'].fillna(0) * 0.3
            )

        return df_featured
    
    def normalize_data(self, df):
        numerical_cols = df.select_dtypes(include=[np.number]).columns
        scaler = StandardScaler()

        df_scaled = df.copy()
        df_scaled[numerical_cols] = scaler.fit_transform(df_scaled[numerical_cols])
        self.scaler = scaler

        print(f"Data normalized")
        return df_scaled

if __name__ == "__main__":
    preprocessor = DataPreprocessor()
    print("Preprocessor created successfully!")
