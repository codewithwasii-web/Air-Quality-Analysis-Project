"""
Data visualization module
"""
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np

class DataVisualizer:
    def __init__(self):
        sns.set_style("whitegrid")
    
    def plot_time_series(self, df, columns=None):
        if "DateTime" not in df.columns:
            return None
        
        if columns is None:
            columns = ["CO(GT)", "NO2(GT)", "C6H6(GT)", "T", "RH"]
            columns = [col for col in columns if col in df.columns]
        
        fig = make_subplots(
            rows=len(columns), cols=1,
            subplot_titles=columns,
            shared_xaxes=True,
            vertical_spacing=0.05
        )
        
        for i, col in enumerate(columns, 1):
            fig.add_trace(
                go.Scatter(x=df["DateTime"], y=df[col], mode="lines", name=col),
                row=i, col=1
            )
        
        fig.update_layout(
            height=300 * len(columns),
            title_text="Time Series Analysis",
            showlegend=True,
            template="plotly_white"
        )
        
        return fig
    
    def plot_correlation_matrix(self, df):
        numerical_cols = df.select_dtypes(include=[np.number]).columns
        corr_matrix = df[numerical_cols].corr()
        
        fig = go.Figure(data=go.Heatmap(
            z=corr_matrix.values,
            x=corr_matrix.columns,
            y=corr_matrix.index,
            colorscale="RdBu",
            zmid=0
        ))
        
        fig.update_layout(
            title="Correlation Matrix",
            width=800,
            height=800,
            template="plotly_white"
        )
        
        return fig
    
    def plot_distributions(self, df, columns=None):
        if columns is None:
            columns = df.select_dtypes(include=[np.number]).columns[:6]
        
        n_cols = 3
        n_rows = (len(columns) + n_cols - 1) // n_cols
        
        fig = make_subplots(
            rows=n_rows, cols=n_cols,
            subplot_titles=columns
        )
        
        for i, col in enumerate(columns):
            row = i // n_cols + 1
            col_num = i % n_cols + 1
            
            fig.add_trace(
                go.Histogram(x=df[col], name=col, nbinsx=50),
                row=row, col=col_num
            )
        
        fig.update_layout(
            height=300 * n_rows,
            title_text="Distribution of Parameters",
            showlegend=False,
            template="plotly_white"
        )
        
        return fig

if __name__ == "__main__":
    visualizer = DataVisualizer()
    print("Visualizer created successfully!")
