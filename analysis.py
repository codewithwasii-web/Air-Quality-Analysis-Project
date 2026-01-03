"""
Statistical analysis module
"""
import pandas as pd
import numpy as np
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

class StatisticalAnalyzer:
    def __init__(self):
        self.results = {}

    def descriptive_statistics(self, df):
        numerical_cols = df.select_dtypes(include=[np.number]).columns

        stats_dict = {
            'mean': df[numerical_cols].mean(),
            'median': df[numerical_cols].median(),
            'std': df[numerical_cols].std(),
            'min': df[numerical_cols].min(),
            'max': df[numerical_cols].max()
        }

        return pd.DataFrame(stats_dict).T
    
    def correlation_analysis(self, df):
        numerical_cols = df.select_dtypes(include=[np.number]).columns
        pearson_corr = df[numerical_cols].corr(method='pearson')
        spearman_corr = df[numerical_cols].corr(method='spearman')

        return {
            'pearson': pearson_corr,
            'spearman': spearman_corr
        }

    def hypothesis_testing(self, df):
        results = {}

        # Test weekend vs weekday
        if 'IsWeekend' in df.columns and 'CO(GT)' in df.columns:
            weekday_co = df[df['IsWeekend'] == 0]['CO(GT)'].dropna()
            weekend_co = df[df['IsWeekend'] == 1]['CO(GT)'].dropna()

            t_stat, t_p = stats.ttest_ind(weekday_co, weekend_co, equal_var=False)
            results['weekend_weekday_co'] = {
                'test': 'T-test',
                'statistic': t_stat,
                'p_value': t_p,
                'conclusion': 'Different' if t_p < 0.05 else 'Similar'
            }

        return results
    
    def generate_report(self, df):
        print("=" * 50)
        print("STATISTICAL ANALYSIS REPORT")
        print("=" * 50)

        print("\n1. DESCRIPTIVE STATISTICS")
        print("-" * 30)
        desc_stats = self.descriptive_statistics(df)
        print(desc_stats.head())

        print("\n2. CORRELATION ANALYSIS")
        print("-" * 30)
        corr_results = self.correlation_analysis(df)
        print("Top correlations:")
        top_corr = corr_results['pearson'].unstack().sort_values(ascending=False)
        top_corr = top_corr[top_corr < 0.999]
        print(top_corr.head(5))

        print("\n3. HYPOTHESIS TESTING")
        print("-" * 30)
        hyp_results = self.hypothesis_testing(df)
        for test_name, result in hyp_results.items():
            print(f"{test_name}:")
            for key, value in result.items():
                print(f"  {key}: {value}")

        return {
            'descriptive_stats': desc_stats,
            'correlation': corr_results,
            'hypothesis_tests': hyp_results
        }

if __name__ == "__main__":
    analyzer = StatisticalAnalyzer()
    print("Analyzer created successfully!")
