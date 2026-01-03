import pandas as pd
import numpy as np
import os

class DataLoader:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        self.create_directories()
    
    def create_directories(self):
        directories = ["raw", "processed", "external"]
        for dir_name in directories:
            path = os.path.join(self.data_dir, dir_name)
            os.makedirs(path, exist_ok=True)
    
    def load_air_quality_data(self):
        np.random.seed(42)
        dates = pd.date_range(start="2004-03-10", periods=1000, freq="h")  # Changed 'H' to 'h'
        
        data = {
            "Date": dates,
            "Time": [d.time() for d in dates],
            "CO(GT)": np.random.lognormal(mean=1.5, sigma=0.5, size=1000),
            "NO2(GT)": np.random.lognormal(mean=2.5, sigma=0.3, size=1000),
            "C6H6(GT)": np.random.lognormal(mean=2, sigma=0.3, size=1000),
            "T": np.random.normal(20, 5, 1000),
            "RH": np.random.normal(50, 15, 1000),
        }
        
        df = pd.DataFrame(data)
        
        for col in df.columns[2:]:
            mask = np.random.random(1000) < 0.05
            df.loc[mask, col] = np.nan
        
        df.to_csv(os.path.join(self.data_dir, "raw", "air_quality.csv"), index=False)
        print(f"Dataset created: {df.shape}")
        return df

if __name__ == "__main__":
    loader = DataLoader()
    df = loader.load_air_quality_data()
    print("Data loaded successfully!")
