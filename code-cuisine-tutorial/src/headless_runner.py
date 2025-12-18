
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import json
import logging
from pathlib import Path
import warnings

warnings.filterwarnings('ignore')

# Set visualization style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette('husl')

def setup_logger(name='FoodTruckBI', log_file='../logs/automation.log'):
    """Configure professional logging system."""
    
    # Create logs directory if it doesn't exist
    log_path = Path(log_file).parent
    log_path.mkdir(parents=True, exist_ok=True)
    
    # Configure logger
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    
    # Remove existing handlers to avoid duplicates
    logger.handlers = []
    
    # File handler - logs everything to file
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(logging.INFO)
    file_format = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    file_handler.setFormatter(file_format)
    logger.addHandler(file_handler)
    
    # Console handler - shows important info in notebook
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_format = logging.Formatter('%(levelname)s: %(message)s')
    console_handler.setFormatter(console_format)
    logger.addHandler(console_handler)
    
    return logger

# Initialize logger
logger = setup_logger()

class AutomationConfig:
    """Configuration manager for automated systems."""
    
    def __init__(self, config_file='../config/automation_config.json'):
        self.config_file = config_file
        self.config = self.load_config()
        logger.info(f"Configuration loaded from {config_file}")
    
    def load_config(self):
        """Load configuration from JSON file with fallback to defaults."""
        default_config = {
            'data_sources': {
                'sales_data': '../datasets/sales_data.csv',
                'historical_sales': '../datasets/historical_sales.csv'
            },
            'output_paths': {
                'reports': '../reports/',
                'visualizations': '../visualizations/'
            },
            'schedule': {
                'daily_report_time': '06:00',
                'forecast_update_time': '07:00'
            },
            'alerts': {
                'revenue_threshold': 500,
                'satisfaction_threshold': 3.5
            },
            'email': {
                'enabled': False,
                'recipients': ['maya@codetacos.com']
            }
        }
        
        try:
            # Try to load from file
            config_path = Path(self.config_file)
            if config_path.exists():
                with open(config_path, 'r') as f:
                    loaded_config = json.load(f)
                logger.info("Configuration file loaded successfully")
                return loaded_config
            else:
                # Create default config file
                config_path.parent.mkdir(parents=True, exist_ok=True)
                with open(config_path, 'w') as f:
                    json.dump(default_config, f, indent=2)
                logger.info("Default configuration file created")
                return default_config
        except Exception as e:
            logger.warning(f"Error loading config file: {e}. Using defaults.")
            return default_config
    
    def get(self, *keys, default=None):
        """Safely retrieve nested configuration values."""
        value = self.config
        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default
        return value

def handle_errors(func):
    """Decorator for robust error handling."""
    def wrapper(*args, **kwargs):
        try:
            result = func(*args, **kwargs)
            logger.info(f"{func.__name__} completed successfully")
            return result
        except FileNotFoundError as e:
            logger.error(f"File not found in {func.__name__}: {e}")
            return None
        except pd.errors.EmptyDataError:
            logger.error(f"Empty data file in {func.__name__}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error in {func.__name__}: {e}")
            return None
    return wrapper

class DataPipeline:
    """Automated data processing pipeline with validation and logging."""
    
    def __init__(self, config):
        self.config = config
        self.data = None
        self.processed_data = None
        logger.info("Data pipeline initialized")
    
    @handle_errors
    def extract_data(self):
        """Extract data from source (ETL Step 1)."""
        logger.info("Starting data extraction...")
        
        # For demo, generate synthetic data
        np.random.seed(42)
        dates = pd.date_range(end=datetime.now(), periods=30, freq='D')
        
        data = pd.DataFrame({
            'date': dates,
            'vendor': np.random.choice(['Code Tacos', 'Script Burgers', 'Debug Donuts'], 30),
            'location': np.random.choice(['Burnaby Studios', 'Vancouver Lot', 'Surrey Set'], 30),
            'revenue': np.random.randint(300, 1500, 30),
            'orders': np.random.randint(20, 80, 30),
            'satisfaction': np.random.uniform(3.0, 5.0, 30)
        })
        
        self.data = data
        logger.info(f"Extracted {len(data)} records from {data['date'].min()} to {data['date'].max()}")
        return data
    
    @handle_errors
    def transform_data(self):
        """Transform and clean data (ETL Step 2)."""
        logger.info("Starting data transformation...")
        
        if self.data is None:
            raise ValueError("No data to transform. Run extract_data() first.")
        
        df = self.data.copy()
        df['avg_order_value'] = df['revenue'] / df['orders']
        df['day_of_week'] = df['date'].dt.day_name()
        df['is_weekend'] = df['date'].dt.dayofweek >= 5
        
        if df.isnull().any().any():
            logger.warning("Null values detected - filling with defaults")
            df = df.fillna(0)
        
        revenue_outliers = df[df['revenue'] > df['revenue'].quantile(0.99)]
        if len(revenue_outliers) > 0:
            logger.info(f"Found {len(revenue_outliers)} potential revenue outliers")
        
        days_old = (datetime.now() - df['date'].max()).days
        if days_old > 1:
            logger.warning(f"Data is {days_old} days old - may need refresh")
        
        self.processed_data = df
        logger.info(f"Transformation complete. Created {len(df.columns)} features.")
        return df
    
    @handle_errors
    def load_insights(self):
        """Generate and load business insights (ETL Step 3)."""
        logger.info("Generating business insights...")
        
        if self.processed_data is None:
            raise ValueError("No processed data. Run transform_data() first.")
        
        df = self.processed_data
        
        insights = {
            'total_revenue': df['revenue'].sum(),
            'avg_daily_revenue': df['revenue'].mean(),
            'total_orders': df['orders'].sum(),
            'avg_satisfaction': df['satisfaction'].mean(),
            'top_vendor': df.groupby('vendor')['revenue'].sum().idxmax(),
            'top_location': df.groupby('location')['revenue'].sum().idxmax(),
            'weekend_revenue': df[df['is_weekend']]['revenue'].sum(),
            'weekday_revenue': df[~df['is_weekend']]['revenue'].sum(),
            'data_period_days': len(df),
            'last_updated': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        revenue_threshold = self.config.get('alerts', 'revenue_threshold', default=500)
        satisfaction_threshold = self.config.get('alerts', 'satisfaction_threshold', default=3.5)
        
        low_revenue_days = df[df['revenue'] < revenue_threshold]
        low_satisfaction_days = df[df['satisfaction'] < satisfaction_threshold]
        
        if len(low_revenue_days) > 0:
            logger.warning(f"Alert: {len(low_revenue_days)} days with revenue below ${revenue_threshold}")
            insights['low_revenue_alert'] = True
        
        if len(low_satisfaction_days) > 0:
            logger.warning(f"Alert: {len(low_satisfaction_days)} days with satisfaction below {satisfaction_threshold}")
            insights['low_satisfaction_alert'] = True
        
        logger.info("Business insights generated successfully")
        return insights
    
    def run_pipeline(self):
        """Execute complete ETL pipeline."""
        logger.info("============================================================")
        logger.info("Starting automated data pipeline...")
        logger.info("============================================================")
        
        data = self.extract_data()
        if data is None:
            logger.error("Pipeline failed at extraction step")
            return None
        
        transformed = self.transform_data()
        if transformed is None:
            logger.error("Pipeline failed at transformation step")
            return None
        
        insights = self.load_insights()
        if insights is None:
            logger.error("Pipeline failed at insights generation")
            return None
        
        logger.info("============================================================")
        logger.info("Pipeline completed successfully!")
        logger.info("============================================================")
        
        return insights

class AutomatedReportGenerator:
    """Generate professional reports automatically."""
    
    def __init__(self, pipeline, config):
        self.pipeline = pipeline
        self.config = config
        logger.info("Report generator initialized")
    
    @handle_errors
    def generate_daily_summary(self):
        """Generate comprehensive daily summary report."""
        logger.info("Generating daily summary report...")
        
        insights = self.pipeline.load_insights()
        if not insights:
            return None
        
        report = []
        report.append("="*70)
        report.append("CODE & CUISINE - AUTOMATED DAILY BUSINESS INTELLIGENCE REPORT")
        report.append("="*70)
        report.append(f"\\nGenerated: {insights['last_updated']}")
        report.append(f"Data Period: Last {insights['data_period_days']} days\\n")
        
        report.append("\\n REVENUE ANALYSIS")
        report.append("-" * 70)
        report.append(f"Total Revenue:        ${insights['total_revenue']:>12,.2f}")
        report.append(f"Daily Average:        ${insights['avg_daily_revenue']:>12,.2f}")
        report.append(f"Weekend Revenue:      ${insights['weekend_revenue']:>12,.2f}")
        report.append(f"Weekday Revenue:      ${insights['weekday_revenue']:>12,.2f}")
        
        weekend_pct = (insights['weekend_revenue'] / insights['total_revenue'] * 100)
        report.append(f"Weekend Share:        {weekend_pct:>12.1f}%")
        
        report.append("\\n OPERATIONAL METRICS")
        report.append("-" * 70)
        report.append(f"Total Orders:         {insights['total_orders']:>12,}")
        report.append(f"Avg Satisfaction:     {insights['avg_satisfaction']:>12.2f}/5.0")
        report.append(f"Top Vendor:           {insights['top_vendor']:>20}")
        report.append(f"Top Location:         {insights['top_location']:>20}")
        
        report.append("\\n ALERTS & NOTIFICATIONS")
        report.append("-" * 70)
        
        alert_count = 0
        if 'low_revenue_alert' in insights:
            report.append("Low Revenue Alert: Some days below threshold")
            alert_count += 1
        if 'low_satisfaction_alert' in insights:
            report.append("Low Satisfaction Alert: Customer feedback needs attention")
            alert_count += 1
        
        if alert_count == 0:
            report.append("No alerts - all metrics within normal ranges")
        
        report.append("\\n RECOMMENDATIONS")
        report.append("-" * 70)
        
        if insights['weekend_revenue'] > insights['weekday_revenue']:
            report.append("• Weekend sales are strong - consider weekend marketing campaigns")
        else:
            report.append("• Weekday sales outperform weekends - focus on weekday specials")
        
        if insights['avg_satisfaction'] > 4.0:
            report.append("• High satisfaction scores - leverage for testimonials/reviews")
        elif insights['avg_satisfaction'] < 3.5:
            report.append("• Satisfaction needs improvement - review customer feedback")
        
        report.append(f"• Continue focusing on {insights['top_location']} (top location)")
        
        report.append("\\n" + "=" * 70)
        report.append("End of Report - Have a great day!")
        report.append("=" * 70)
        
        report_text = "\\n".join(report)
        
        # Save report to file
        report_dir = Path(self.config.get('output_paths', 'reports', default='../reports/'))
        report_dir.mkdir(parents=True, exist_ok=True)
        
        report_filename = report_dir / f"daily_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(report_filename, 'w', encoding='utf-8') as f:
            f.write(report_text)
        
        logger.info(f"Report saved to {report_filename}")
        
        return report_text

def main():
    """Main function to run the headless automation."""
    logger.info("Food Truck BI Automation System Initialized")
    
    # Define paths relative to the project root
    PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
    config_file = PROJECT_ROOT / 'code-cuisine-tutorial' / 'config' / 'automation_config.json'

    # Adjust paths in the default config to be relative to the project root
    class PatchedAutomationConfig(AutomationConfig):
        def load_config(self):
            config = super().load_config()
            for key, path in config['data_sources'].items():
                config['data_sources'][key] = str(PROJECT_ROOT / path.lstrip('../'))
            for key, path in config['output_paths'].items():
                config['output_paths'][key] = str(PROJECT_ROOT / path.lstrip('../'))
            return config

    config = PatchedAutomationConfig(config_file=config_file)
    
    pipeline = DataPipeline(config)
    insights = pipeline.run_pipeline()
    
    if insights:
        reporter = AutomatedReportGenerator(pipeline, config)
        report = reporter.generate_daily_summary()
        if report:
            print(report)
            print("\\nAutomation finished successfully!")

if __name__ == "__main__":
    main()
