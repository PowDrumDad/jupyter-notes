"""
Plotting Utilities for Code & Cuisine Tutorial Series
Common visualization functions to reduce code duplication across episodes.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from typing import Optional, List, Tuple


# Set default style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette('husl')


def setup_plot_style(style: str = 'seaborn-v0_8-darkgrid', palette: str = 'husl'):
    """
    Set up matplotlib and seaborn style for consistent visualizations.
    
    Args:
        style: Matplotlib style name
        palette: Seaborn color palette
    """
    plt.style.use(style)
    sns.set_palette(palette)


def create_revenue_line_chart(df: pd.DataFrame, 
                               date_col: str = 'date', 
                               revenue_col: str = 'revenue',
                               title: str = 'Revenue Trend',
                               figsize: Tuple[int, int] = (12, 6)) -> plt.Figure:
    """
    Create a line chart showing revenue over time.
    
    Args:
        df: DataFrame with date and revenue columns
        date_col: Name of date column
        revenue_col: Name of revenue column
        title: Chart title
        figsize: Figure size (width, height)
        
    Returns:
        Matplotlib figure object
    """
    fig, ax = plt.subplots(figsize=figsize)
    
    ax.plot(df[date_col], df[revenue_col], linewidth=2, marker='o', markersize=4)
    ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Revenue ($)', fontsize=12)
    ax.grid(True, alpha=0.3)
    
    # Format y-axis as currency
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x:,.0f}'))
    
    # Rotate x-axis labels
    plt.xticks(rotation=45, ha='right')
    
    plt.tight_layout()
    return fig


def create_bar_chart(categories: List[str], 
                      values: List[float],
                      title: str = 'Comparison',
                      xlabel: str = 'Category',
                      ylabel: str = 'Value',
                      figsize: Tuple[int, int] = (10, 6),
                      horizontal: bool = False) -> plt.Figure:
    """
    Create a bar chart for comparing categories.
    
    Args:
        categories: List of category names
        values: List of values for each category
        title: Chart title
        xlabel: X-axis label
        ylabel: Y-axis label
        figsize: Figure size
        horizontal: If True, create horizontal bar chart
        
    Returns:
        Matplotlib figure object
    """
    fig, ax = plt.subplots(figsize=figsize)
    
    if horizontal:
        ax.barh(categories, values)
        ax.set_xlabel(ylabel, fontsize=12)
        ax.set_ylabel(xlabel, fontsize=12)
    else:
        ax.bar(categories, values)
        ax.set_xlabel(xlabel, fontsize=12)
        ax.set_ylabel(ylabel, fontsize=12)
        plt.xticks(rotation=45, ha='right')
    
    ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
    ax.grid(True, alpha=0.3, axis='y' if not horizontal else 'x')
    
    plt.tight_layout()
    return fig


def create_pie_chart(labels: List[str],
                      sizes: List[float],
                      title: str = 'Distribution',
                      figsize: Tuple[int, int] = (10, 8)) -> plt.Figure:
    """
    Create a pie chart showing proportions.
    
    Args:
        labels: Category labels
        sizes: Values for each category
        title: Chart title
        figsize: Figure size
        
    Returns:
        Matplotlib figure object
    """
    fig, ax = plt.subplots(figsize=figsize)
    
    colors = sns.color_palette('husl', len(labels))
    explode = [0.05] * len(labels)  # Slight separation
    
    ax.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90,
           colors=colors, explode=explode, shadow=True)
    ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
    
    plt.tight_layout()
    return fig


def create_scatter_plot(x: List[float],
                        y: List[float],
                        title: str = 'Scatter Plot',
                        xlabel: str = 'X',
                        ylabel: str = 'Y',
                        figsize: Tuple[int, int] = (10, 6),
                        add_trendline: bool = False) -> plt.Figure:
    """
    Create a scatter plot showing relationship between two variables.
    
    Args:
        x: X-axis values
        y: Y-axis values
        title: Chart title
        xlabel: X-axis label
        ylabel: Y-axis label
        figsize: Figure size
        add_trendline: If True, add linear regression line
        
    Returns:
        Matplotlib figure object
    """
    fig, ax = plt.subplots(figsize=figsize)
    
    ax.scatter(x, y, alpha=0.6, s=100)
    
    if add_trendline:
        z = np.polyfit(x, y, 1)
        p = np.poly1d(z)
        ax.plot(x, p(x), "r--", alpha=0.8, linewidth=2, label='Trend')
        ax.legend()
    
    ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel(xlabel, fontsize=12)
    ax.set_ylabel(ylabel, fontsize=12)
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    return fig


def create_correlation_heatmap(df: pd.DataFrame,
                                title: str = 'Correlation Matrix',
                                figsize: Tuple[int, int] = (10, 8),
                                annot: bool = True) -> plt.Figure:
    """
    Create a heatmap showing correlations between variables.
    
    Args:
        df: DataFrame with numerical columns
        title: Chart title
        figsize: Figure size
        annot: If True, show correlation values
        
    Returns:
        Matplotlib figure object
    """
    fig, ax = plt.subplots(figsize=figsize)
    
    corr = df.corr()
    sns.heatmap(corr, annot=annot, fmt='.2f', cmap='coolwarm', 
                center=0, square=True, linewidths=1, ax=ax)
    
    ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
    
    plt.tight_layout()
    return fig


def create_multi_panel_dashboard(data_dict: dict,
                                  title: str = 'Dashboard',
                                  figsize: Tuple[int, int] = (16, 12)) -> plt.Figure:
    """
    Create a multi-panel dashboard with multiple charts.
    
    Args:
        data_dict: Dictionary with panel configs
            Format: {
                'panel1': {'type': 'line', 'data': df, 'params': {...}},
                'panel2': {'type': 'bar', 'data': [...], 'params': {...}},
                ...
            }
        title: Overall dashboard title
        figsize: Figure size
        
    Returns:
        Matplotlib figure object
    """
    num_panels = len(data_dict)
    rows = (num_panels + 1) // 2
    cols = 2 if num_panels > 1 else 1
    
    fig = plt.figure(figsize=figsize)
    fig.suptitle(title, fontsize=18, fontweight='bold', y=0.995)
    
    for idx, (panel_name, panel_config) in enumerate(data_dict.items(), 1):
        ax = fig.add_subplot(rows, cols, idx)
        
        chart_type = panel_config.get('type', 'line')
        data = panel_config.get('data')
        params = panel_config.get('params', {})
        
        # Simple implementation - can be extended
        if chart_type == 'line':
            ax.plot(data)
        elif chart_type == 'bar':
            ax.bar(range(len(data)), data)
        elif chart_type == 'scatter':
            ax.scatter(data[0], data[1])
        
        ax.set_title(params.get('title', panel_name))
        ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    return fig


def save_figure(fig: plt.Figure, filename: str, dpi: int = 300):
    """
    Save figure to file.
    
    Args:
        fig: Matplotlib figure
        filename: Output filename
        dpi: Resolution in dots per inch
    """
    fig.savefig(filename, dpi=dpi, bbox_inches='tight')
    print(f"📊 Figure saved: {filename}")


def show_summary_stats(df: pd.DataFrame, columns: Optional[List[str]] = None):
    """
    Display summary statistics for DataFrame columns.
    
    Args:
        df: DataFrame to analyze
        columns: Specific columns to summarize (None for all numeric)
    """
    if columns:
        df_subset = df[columns]
    else:
        df_subset = df.select_dtypes(include=[np.number])
    
    print("=" * 60)
    print("📊 SUMMARY STATISTICS")
    print("=" * 60)
    print(df_subset.describe())
    print("=" * 60)
