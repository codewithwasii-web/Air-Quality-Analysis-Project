import sys
import os
sys.path.append("src")

print("="*60)
print("AIR QUALITY ANALYSIS PROJECT - MAIN SCRIPT")
print("="*60)

try:
    # Import modules
    from data_loader import DataLoader

    print("\n1. LOADING DATA")
    print("-"*40)
    loader = DataLoader()
    df = loader.load_air_quality_data()
    print(f"✓ Data loaded: {df.shape}")

    # Check if we have preprocessing
    try:
        from preprocessing import DataPreprocessor

        print("\n2. CLEANING DATA")
        print("-"*40)
        preprocessor = DataPreprocessor()
        df_clean = preprocessor.clean_data(df)
        print(f"✓ Data cleaned: {df_clean.shape}")

        df_imputed = preprocessor.impute_missing_values(df_clean)
        df_featured = preprocessor.engineer_features(df_imputed)
        print(f"✓ Features engineered: {df_featured.shape}")

        # Save processed data - FIXED: Use forward slashes or double backslashes
        os.makedirs("data/processed", exist_ok=True)
        df_featured.to_csv("data/processed/air_quality_processed.csv", index=False)
        print("✓ Saved: data/processed/air_quality_processed.csv")

    except ImportError:
        print("\n⚠ Preprocessing module not found, using raw data")
        df_featured = df

    # Check if we have visualization
    try:
        from visualization import DataVisualizer

        print("\n3. CREATING VISUALIZATIONS")
        print("-"*40)
        visualizer = DataVisualizer()

        os.makedirs("visualizations", exist_ok=True)

        # Create time series plot
        if "DateTime" in df_featured.columns or ("Date" in df_featured.columns and "Time" in df_featured.columns):
            fig = visualizer.plot_time_series(df_featured)
            if fig:
                fig.write_html("visualizations/time_series.html")
                print("✓ Created: visualizations/time_series.html")

        # Create correlation matrix
        corr_fig = visualizer.plot_correlation_matrix(df_featured)
        if corr_fig:
            corr_fig.write_html("visualizations/correlation.html")
            print("✓ Created: visualizations/correlation.html")

    except ImportError:
        print("\n⚠ Visualization module not found, creating basic plots with matplotlib")
        import matplotlib.pyplot as plt

        os.makedirs("visualizations", exist_ok=True)

        # Create basic plots
        plt.figure(figsize=(12, 6))
        if "CO(GT)" in df_featured.columns:
            plt.plot(df_featured["CO(GT)"].head(100), label="CO")
        if "NO2(GT)" in df_featured.columns:
            plt.plot(df_featured["NO2(GT)"].head(100), label="NO2")
        plt.xlabel("Sample")
        plt.ylabel("Concentration")
        plt.title("Air Quality Parameters")
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.savefig("visualizations/basic_plot.png", dpi=100)
        print("✓ Created: visualizations/basic_plot.png")
        plt.close()

    # Basic analysis
    print("\n4. BASIC ANALYSIS")
    print("-"*40)
    print(f"Data Shape: {df_featured.shape}")
    print(f"Columns: {list(df_featured.columns)}")

    if "CO(GT)" in df_featured.columns:
        print(f"\nCO Statistics:")
        print(f"  Mean: {df_featured['CO(GT)'].mean():.2f}")
        print(f"  Std: {df_featured['CO(GT)'].std():.2f}")
        print(f"  Min: {df_featured['CO(GT)'].min():.2f}")
        print(f"  Max: {df_featured['CO(GT)'].max():.2f}")

    print("\n" + "="*60)
    print("PROJECT EXECUTED SUCCESSFULLY!")
    print("="*60)
    print("\nGenerated files should be in:")
    print("- data/processed/")
    print("- visualizations/")

except ImportError as e:
    print(f"\n✗ Import Error: {e}")
    print("\nPlease install missing packages:")
    print("pip install pandas numpy matplotlib seaborn plotly")

except Exception as e:
    print(f"\n✗ Error: {e}")
    import traceback
    traceback.print_exc()
