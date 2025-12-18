"""
Code & Cuisine Tutorial Series - Utility Modules
Centralized utilities for data generation, plotting, state management, and quiz validation.
"""

from .state_manager import StateManager, load_player_state, initialize_episode
from .quiz_validator import EnhancedQuizSystem, CodeValidator
from .data_generator import (
    generate_daily_sales,
    generate_customer_data,
    generate_menu_performance,
    generate_vendor_data,
    MAYA_DAILY_SALES,
    MAYA_CUSTOMERS,
    MAYA_MENU,
    MAYA_VENDORS
)
from .plot_utils import (
    setup_plot_style,
    create_revenue_line_chart,
    create_bar_chart,
    create_pie_chart,
    create_scatter_plot,
    create_correlation_heatmap,
    save_figure,
    show_summary_stats
)
from .common_utils import (
    print_section_header,
    print_achievement,
    format_currency,
    format_percentage,
    create_business_summary,
    print_dataframe_info,
    validate_data_quality,
    Timer,
    BUSINESS_METRICS,
    EPISODE_XP_REWARDS
)

__version__ = '1.0.0'
__author__ = 'Code & Cuisine Tutorial Team'

__all__ = [
    # State Management
    'StateManager',
    'load_player_state',
    'initialize_episode',
    
    # Quiz System
    'EnhancedQuizSystem',
    'CodeValidator',
    
    # Data Generation
    'generate_daily_sales',
    'generate_customer_data',
    'generate_menu_performance',
    'generate_vendor_data',
    'MAYA_DAILY_SALES',
    'MAYA_CUSTOMERS',
    'MAYA_MENU',
    'MAYA_VENDORS',
    
    # Plotting
    'setup_plot_style',
    'create_revenue_line_chart',
    'create_bar_chart',
    'create_pie_chart',
    'create_scatter_plot',
    'create_correlation_heatmap',
    'save_figure',
    'show_summary_stats',
    
    # Common Utilities
    'print_section_header',
    'print_achievement',
    'format_currency',
    'format_percentage',
    'create_business_summary',
    'print_dataframe_info',
    'validate_data_quality',
    'Timer',
    'BUSINESS_METRICS',
    'EPISODE_XP_REWARDS',
]
