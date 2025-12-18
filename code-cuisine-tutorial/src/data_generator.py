"""
Data Generation Utilities for Code & Cuisine Tutorial Series
Centralized synthetic data creation for consistent datasets across episodes.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Optional, Tuple


def generate_daily_sales(num_days: int = 60,
                         start_date: str = '2025-09-01',
                         base_revenue: float = 1200,
                         trend: float = 5.0,
                         seasonality: bool = True,
                         noise: float = 100,
                         random_seed: int = 42) -> pd.DataFrame:
    """
    Generate synthetic daily sales data with trend and seasonality.
    
    Args:
        num_days: Number of days of data
        start_date: Starting date (YYYY-MM-DD)
        base_revenue: Base daily revenue
        trend: Daily revenue increase
        seasonality: If True, add weekly seasonality (higher on weekends)
        noise: Random variation (standard deviation)
        random_seed: Random seed for reproducibility
        
    Returns:
        DataFrame with columns: date, revenue, day_of_week, is_weekend
    """
    np.random.seed(random_seed)
    
    # Generate date range
    dates = pd.date_range(start=start_date, periods=num_days, freq='D')
    
    # Base trend
    revenue = base_revenue + trend * np.arange(num_days)
    
    # Add seasonality (weekends higher)
    if seasonality:
        day_of_week = dates.dayofweek
        weekend_boost = np.where(day_of_week >= 5, 300, 0)
        revenue = revenue + weekend_boost
    
    # Add noise
    revenue = revenue + np.random.normal(0, noise, num_days)
    
    # Round to 2 decimals
    revenue = np.round(revenue, 2)
    
    df = pd.DataFrame({
        'date': dates,
        'revenue': revenue,
        'day_of_week': dates.day_name(),
        'is_weekend': dates.dayofweek >= 5
    })
    
    return df


def generate_customer_data(num_customers: int = 500,
                           random_seed: int = 42) -> pd.DataFrame:
    """
    Generate synthetic customer transaction data.
    
    Args:
        num_customers: Number of customer records
        random_seed: Random seed for reproducibility
        
    Returns:
        DataFrame with customer demographics and order info
    """
    np.random.seed(random_seed)
    
    data = {
        'customer_id': range(1, num_customers + 1),
        'age': np.random.randint(18, 65, size=num_customers),
        'time_of_day': np.random.choice(
            ['Breakfast', 'Lunch', 'Dinner'], 
            size=num_customers, 
            p=[0.25, 0.5, 0.25]
        ),
        'day_of_week': np.random.choice(
            ['Weekday', 'Weekend'], 
            size=num_customers, 
            p=[0.7, 0.3]
        ),
        'order_total': np.random.normal(25, 8, size=num_customers).round(2),
        'crew_type': np.random.choice(
            ['Cast', 'Production', 'Stunts', 'VFX', 'Other'],
            size=num_customers, 
            p=[0.15, 0.4, 0.1, 0.15, 0.2]
        ),
        'satisfaction': np.random.uniform(3.0, 5.0, size=num_customers).round(1)
    }
    
    df = pd.DataFrame(data)
    
    # Ensure order_total is positive
    df['order_total'] = df['order_total'].clip(lower=5.0)
    
    return df


def generate_menu_performance(num_items: int = 10,
                              num_days: int = 30,
                              random_seed: int = 42) -> pd.DataFrame:
    """
    Generate menu item performance data.
    
    Args:
        num_items: Number of menu items
        num_days: Number of days of data
        random_seed: Random seed for reproducibility
        
    Returns:
        DataFrame with menu item sales over time
    """
    np.random.seed(random_seed)
    
    menu_items = [
        'BC Breakfast Burrito', 'Director\'s Coffee', 'Film Crew Lunch Box',
        'Script Supervisor Salad', 'Craft Services Combo', 'Producer\'s Plate',
        'Camera Crew Quesadilla', 'Gaffer\'s Grilled Cheese', 'Sound Mixer Special',
        'PA\'s Power Bowl'
    ][:num_items]
    
    dates = pd.date_range(start='2025-09-01', periods=num_days, freq='D')
    
    records = []
    for item in menu_items:
        # Each item has different base popularity
        base_sales = np.random.randint(20, 80)
        
        for date in dates:
            sales = base_sales + np.random.randint(-10, 15)
            revenue = sales * np.random.uniform(8, 18)
            
            records.append({
                'date': date,
                'item': item,
                'units_sold': max(0, sales),
                'revenue': round(revenue, 2)
            })
    
    return pd.DataFrame(records)


def generate_vendor_data(num_vendors: int = 3,
                        num_locations: int = 3,
                        num_records: int = 100,
                        random_seed: int = 42) -> pd.DataFrame:
    """
    Generate data for multiple food truck vendors at different locations.
    
    Args:
        num_vendors: Number of vendors
        num_locations: Number of film set locations
        num_records: Total number of transaction records
        random_seed: Random seed
        
    Returns:
        DataFrame with vendor transaction data
    """
    np.random.seed(random_seed)
    
    vendors = [
        'Code Tacos', 'Script Burgers', 'Debug Donuts', 
        'Compile Coffee', 'Runtime Ramen'
    ][:num_vendors]
    
    locations = [
        'Burnaby Studios', 'Vancouver Lot', 'Surrey Set',
        'Richmond Soundstage', 'Squamish Location'
    ][:num_locations]
    
    records = []
    dates = pd.date_range(start='2025-09-01', periods=30, freq='D')
    
    for _ in range(num_records):
        vendor = np.random.choice(vendors)
        location = np.random.choice(locations)
        date = np.random.choice(dates)
        
        # Vendor-specific revenue patterns
        base_revenue = 300 if vendor == 'Code Tacos' else np.random.randint(200, 400)
        revenue = base_revenue + np.random.randint(-100, 200)
        
        records.append({
            'date': date,
            'vendor': vendor,
            'location': location,
            'revenue': max(100, revenue),
            'orders': np.random.randint(15, 60),
            'satisfaction': np.random.uniform(3.0, 5.0).round(1)
        })
    
    df = pd.DataFrame(records)
    df = df.sort_values('date').reset_index(drop=True)
    
    return df


def add_target_variable(df: pd.DataFrame,
                       rules: dict,
                       target_col: str = 'target',
                       noise_rate: float = 0.1,
                       random_seed: int = 42) -> pd.DataFrame:
    """
    Add a target variable based on rules (for supervised learning).
    
    Args:
        df: Input DataFrame
        rules: Dictionary defining conditions for target=1
        target_col: Name of target column to create
        noise_rate: Proportion of labels to flip randomly
        random_seed: Random seed
        
    Returns:
        DataFrame with added target column
    """
    np.random.seed(random_seed)
    
    df = df.copy()
    df[target_col] = 0
    
    # Apply rules (simplified - extend as needed)
    for condition, value in rules.items():
        if condition in df.columns:
            df.loc[df[condition] == value, target_col] = 1
    
    # Add noise
    if noise_rate > 0:
        noise_indices = np.random.choice(
            df.index, 
            size=int(len(df) * noise_rate), 
            replace=False
        )
        df.loc[noise_indices, target_col] = 1 - df.loc[noise_indices, target_col]
    
    return df


def create_ab_test_data(n_control: int = 100,
                       n_treatment: int = 100,
                       control_mean: float = 3.5,
                       treatment_mean: float = 4.0,
                       std: float = 0.5,
                       random_seed: int = 42) -> pd.DataFrame:
    """
    Generate A/B test data for statistical testing.
    
    Args:
        n_control: Number of control group samples
        n_treatment: Number of treatment group samples
        control_mean: Mean value for control group
        treatment_mean: Mean value for treatment group
        std: Standard deviation for both groups
        random_seed: Random seed
        
    Returns:
        DataFrame with group and value columns
    """
    np.random.seed(random_seed)
    
    control_data = np.random.normal(control_mean, std, n_control)
    treatment_data = np.random.normal(treatment_mean, std, n_treatment)
    
    df = pd.DataFrame({
        'group': ['Control'] * n_control + ['Treatment'] * n_treatment,
        'value': np.concatenate([control_data, treatment_data])
    })
    
    return df


# Presets for common scenarios
MAYA_DAILY_SALES = lambda days=60: generate_daily_sales(
    num_days=days, 
    base_revenue=1200, 
    trend=5, 
    seasonality=True
)

MAYA_CUSTOMERS = lambda n=500: generate_customer_data(num_customers=n)

MAYA_MENU = lambda items=10, days=30: generate_menu_performance(
    num_items=items, 
    num_days=days
)

MAYA_VENDORS = lambda records=100: generate_vendor_data(num_records=records)
