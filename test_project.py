import sys
import os
sys.path.append("src")

print("Testing Air Quality Project...")
print("="*50)

try:
    # Test basic imports
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    
    print("✓ Core packages imported successfully")
    print(f"Pandas: {pd.__version__}")
    print(f"Numpy: {np.__version__}")
    
    # Create test data
    print("\nCreating test data...")
    dates = pd.date_range(start="2024-01-01", periods=100, freq="H")
    data = {
        "DateTime": dates,
        "CO(GT)": np.random.lognormal(1.5, 0.5, 100),
        "NO2(GT)": np.random.lognormal(2.5, 0.3, 100),
        "Temperature": np.random.normal(20, 5, 100),
        "Humidity": np.random.normal(50, 15, 100)
    }
    
    df = pd.DataFrame(data)
    print(f"Test dataframe created: {df.shape}")
    print("\nFirst 5 rows:")
    print(df.head())
    
    # Basic visualization
    print("\nCreating visualization...")
    plt.figure(figsize=(10, 6))
    plt.plot(df["DateTime"], df["CO(GT)"], label="CO")
    plt.plot(df["DateTime"], df["NO2(GT)"], label="NO2")
    plt.xlabel("Time")
    plt.ylabel("Concentration")
    plt.title("Air Quality Test")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    
    # Save plot
    os.makedirs("visualizations", exist_ok=True)
    plt.savefig("visualizations/test_plot.png", dpi=100)
    print("✓ Plot saved: visualizations/test_plot.png")
    
    # Basic analysis
    print("\nBasic statistics:")
    print(df.describe())
    
    print("\n" + "="*50)
    print("PROJECT TEST SUCCESSFUL!")
    print("="*50)
    
except ImportError as e:
    print(f"\n✗ Import error: {e}")
    print("Please install missing package with: pip install [package-name]")
except Exception as e:
    print(f"\n✗ Error: {e}")
