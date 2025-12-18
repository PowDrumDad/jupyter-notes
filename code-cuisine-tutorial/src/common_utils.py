"""
Common Utilities for Code & Cuisine Tutorial Series
General helper functions used across multiple episodes.
"""

import pandas as pd
import numpy as np
from typing import Any, Dict, List, Optional
from datetime import datetime


def print_section_header(title: str, width: int = 60, char: str = '='):
    """
    Print a formatted section header.
    
    Args:
        title: Header text
        width: Total width of header
        char: Character to use for border
    """
    print()
    print(char * width)
    print(f"  {title}")
    print(char * width)
    print()


def print_achievement(achievement_name: str, xp: int = 100):
    """
    Print an achievement unlock message.
    
    Args:
        achievement_name: Name of achievement
        xp: XP points awarded
    """
    print()
    print("=" * 60)
    print("🏆 ACHIEVEMENT UNLOCKED!")
    print(f"   {achievement_name}")
    print(f"⭐ +{xp} XP")
    print("=" * 60)
    print()


def calculate_percentage_change(old_value: float, new_value: float) -> float:
    """
    Calculate percentage change between two values.
    
    Args:
        old_value: Original value
        new_value: New value
        
    Returns:
        Percentage change (positive or negative)
    """
    if old_value == 0:
        return 0.0 if new_value == 0 else float('inf')
    
    return ((new_value - old_value) / old_value) * 100


def format_currency(amount: float, decimals: int = 2) -> str:
    """
    Format number as currency.
    
    Args:
        amount: Dollar amount
        decimals: Number of decimal places
        
    Returns:
        Formatted string like "$1,234.56"
    """
    return f"${amount:,.{decimals}f}"


def format_percentage(value: float, decimals: int = 1) -> str:
    """
    Format number as percentage.
    
    Args:
        value: Percentage value (e.g., 25.5 for 25.5%)
        decimals: Number of decimal places
        
    Returns:
        Formatted string like "25.5%"
    """
    return f"{value:.{decimals}f}%"


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean DataFrame column names (lowercase, underscores).
    
    Args:
        df: Input DataFrame
        
    Returns:
        DataFrame with cleaned column names
    """
    df = df.copy()
    df.columns = (
        df.columns
        .str.lower()
        .str.replace(' ', '_')
        .str.replace('[^a-z0-9_]', '', regex=True)
    )
    return df


def detect_outliers_iqr(series: pd.Series, 
                        multiplier: float = 1.5) -> pd.Series:
    """
    Detect outliers using Interquartile Range (IQR) method.
    
    Args:
        series: Pandas Series to analyze
        multiplier: IQR multiplier (1.5 is standard, 3.0 is extreme)
        
    Returns:
        Boolean Series indicating outliers
    """
    Q1 = series.quantile(0.25)
    Q3 = series.quantile(0.75)
    IQR = Q3 - Q1
    
    lower_bound = Q1 - multiplier * IQR
    upper_bound = Q3 + multiplier * IQR
    
    return (series < lower_bound) | (series > upper_bound)


def create_business_summary(revenue: float,
                            orders: int,
                            satisfaction: float,
                            previous_revenue: Optional[float] = None) -> Dict[str, Any]:
    """
    Create a business metrics summary dictionary.
    
    Args:
        revenue: Total revenue
        orders: Number of orders
        satisfaction: Average satisfaction score
        previous_revenue: Previous period revenue (for comparison)
        
    Returns:
        Dictionary with formatted metrics
    """
    avg_order_value = revenue / orders if orders > 0 else 0
    
    summary = {
        'total_revenue': format_currency(revenue),
        'total_orders': orders,
        'avg_order_value': format_currency(avg_order_value),
        'avg_satisfaction': f"{satisfaction:.1f}/5.0"
    }
    
    if previous_revenue is not None:
        change = calculate_percentage_change(previous_revenue, revenue)
        summary['revenue_change'] = format_percentage(change)
        summary['trend'] = '📈' if change > 0 else '📉' if change < 0 else '➡️'
    
    return summary


def print_dataframe_info(df: pd.DataFrame, name: str = "DataFrame"):
    """
    Print useful information about a DataFrame.
    
    Args:
        df: DataFrame to analyze
        name: Name to display
    """
    print(f"\n{'='*60}")
    print(f"📊 {name} Information")
    print('='*60)
    print(f"Shape: {df.shape[0]} rows × {df.shape[1]} columns")
    print(f"\nColumns: {', '.join(df.columns.tolist())}")
    print(f"\nData Types:")
    print(df.dtypes)
    print(f"\nMissing Values:")
    missing = df.isnull().sum()
    print(missing[missing > 0] if missing.sum() > 0 else "None")
    print('='*60)


def validate_data_quality(df: pd.DataFrame, 
                          required_columns: Optional[List[str]] = None,
                          max_missing_pct: float = 0.1) -> Tuple[bool, List[str]]:
    """
    Validate DataFrame data quality.
    
    Args:
        df: DataFrame to validate
        required_columns: List of columns that must exist
        max_missing_pct: Maximum allowed missing data percentage
        
    Returns:
        Tuple of (is_valid, list_of_issues)
    """
    issues = []
    
    # Check required columns
    if required_columns:
        missing_cols = set(required_columns) - set(df.columns)
        if missing_cols:
            issues.append(f"Missing required columns: {missing_cols}")
    
    # Check for excessive missing data
    missing_pct = df.isnull().sum() / len(df)
    excessive = missing_pct[missing_pct > max_missing_pct]
    if len(excessive) > 0:
        issues.append(f"Columns with >{max_missing_pct*100}% missing: {excessive.index.tolist()}")
    
    # Check for duplicates
    if df.duplicated().sum() > 0:
        issues.append(f"Found {df.duplicated().sum()} duplicate rows")
    
    # Check for empty DataFrame
    if len(df) == 0:
        issues.append("DataFrame is empty")
    
    is_valid = len(issues) == 0
    return is_valid, issues


def create_date_features(df: pd.DataFrame, 
                         date_col: str = 'date') -> pd.DataFrame:
    """
    Create additional date-based features from a date column.
    
    Args:
        df: DataFrame with date column
        date_col: Name of date column
        
    Returns:
        DataFrame with added features
    """
    df = df.copy()
    
    # Ensure date column is datetime
    if not pd.api.types.is_datetime64_any_dtype(df[date_col]):
        df[date_col] = pd.to_datetime(df[date_col])
    
    # Extract features
    df['year'] = df[date_col].dt.year
    df['month'] = df[date_col].dt.month
    df['day'] = df[date_col].dt.day
    df['day_of_week'] = df[date_col].dt.dayofweek
    df['day_name'] = df[date_col].dt.day_name()
    df['is_weekend'] = df[date_col].dt.dayofweek >= 5
    df['quarter'] = df[date_col].dt.quarter
    
    return df


def bin_continuous_variable(series: pd.Series,
                            bins: int = 5,
                            labels: Optional[List[str]] = None) -> pd.Series:
    """
    Bin a continuous variable into categories.
    
    Args:
        series: Continuous variable to bin
        bins: Number of bins or list of bin edges
        labels: Optional labels for bins
        
    Returns:
        Categorical series
    """
    return pd.cut(series, bins=bins, labels=labels)


def safe_divide(numerator: float, denominator: float, 
                default: float = 0.0) -> float:
    """
    Safely divide two numbers, handling division by zero.
    
    Args:
        numerator: Top number
        denominator: Bottom number
        default: Value to return if denominator is 0
        
    Returns:
        Result of division or default
    """
    return numerator / denominator if denominator != 0 else default


def progress_bar(current: int, total: int, bar_length: int = 40):
    """
    Print a progress bar.
    
    Args:
        current: Current progress
        total: Total items
        bar_length: Length of progress bar in characters
    """
    percent = current / total
    filled = int(bar_length * percent)
    bar = '█' * filled + '-' * (bar_length - filled)
    
    print(f'\rProgress: |{bar}| {percent*100:.1f}% ({current}/{total})', end='', flush=True)
    
    if current == total:
        print()  # New line when complete


class Timer:
    """Context manager for timing code execution."""
    
    def __init__(self, name: str = "Operation"):
        self.name = name
        self.start_time = None
    
    def __enter__(self):
        self.start_time = datetime.now()
        print(f"⏱️  {self.name} started...")
        return self
    
    def __exit__(self, *args):
        elapsed = (datetime.now() - self.start_time).total_seconds()
        print(f"✅ {self.name} completed in {elapsed:.2f} seconds")


# Constants for Food Truck Business
BUSINESS_METRICS = {
    'excellent_satisfaction': 4.5,
    'good_satisfaction': 4.0,
    'acceptable_satisfaction': 3.5,
    'target_revenue_growth': 10.0,  # percent
    'min_daily_orders': 20,
    'max_daily_orders': 100
}


EPISODE_XP_REWARDS = {
    1: 650,
    2: 800,
    3: 900,
    4: 1500,
    5: 1750,
    6: 2000,
    7: 1600,
    8: 2500,
    9: 3000,
    10: 5000,
    11: 300
}
