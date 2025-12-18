
import sys
import os
from pathlib import Path
import pytest
from unittest.mock import MagicMock, patch
import pandas as pd
from datetime import datetime

# Add the src directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from headless_runner import AutomationConfig, DataPipeline, AutomatedReportGenerator, setup_logger

# Setup a logger for tests
test_logger = setup_logger('TestLogger', 'test_automation.log')

@pytest.fixture
def mock_config_file(tmp_path):
    """Create a mock config file for testing."""
    config_dir = tmp_path / "config"
    config_dir.mkdir()
    config_file = config_dir / "automation_config.json"
    config_data = {
        "data_sources": {"sales_data": "dummy_sales.csv"},
        "output_paths": {"reports": str(tmp_path / "reports")},
        "alerts": {"revenue_threshold": 600, "satisfaction_threshold": 3.0},
    }
    with open(config_file, 'w') as f:
        f.write(str(config_data).replace("'", '"'))
    return config_file

@pytest.fixture
def automation_config(mock_config_file):
    """Fixture for AutomationConfig."""
    return AutomationConfig(config_file=mock_config_file)

@pytest.fixture
def data_pipeline(automation_config):
    """Fixture for DataPipeline."""
    return DataPipeline(automation_config)

@pytest.fixture
def mock_pipeline():
    """Fixture for a mocked DataPipeline."""
    pipeline = MagicMock(spec=DataPipeline)
    pipeline.load_insights.return_value = {
        'total_revenue': 10000,
        'avg_daily_revenue': 500,
        'weekend_revenue': 3000,
        'weekday_revenue': 7000,
        'total_orders': 200,
        'avg_satisfaction': 4.5,
        'top_vendor': 'Test Vendor',
        'top_location': 'Test Location',
        'data_period_days': 20,
        'last_updated': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'low_revenue_alert': True,
    }
    return pipeline

def test_automation_config_loading(automation_config):
    """Test that AutomationConfig loads configuration correctly."""
    assert automation_config.get('alerts', 'revenue_threshold') == 600
    assert automation_config.get('output_paths', 'reports') is not None

def test_data_pipeline_extraction(data_pipeline):
    """Test the data extraction step of the pipeline."""
    with patch('pandas.DataFrame.to_csv'):  # Prevent writing CSVs
        data = data_pipeline.extract_data()
        assert data is not None
        assert not data.empty
        assert 'date' in data.columns
        assert len(data) == 30

def test_data_pipeline_transformation(data_pipeline):
    """Test the data transformation step."""
    data_pipeline.extract_data()
    transformed_data = data_pipeline.transform_data()
    assert transformed_data is not None
    assert 'avg_order_value' in transformed_data.columns
    assert 'is_weekend' in transformed_data.columns

def test_data_pipeline_insights(data_pipeline):
    """Test the insight generation step."""
    data_pipeline.extract_data()
    data_pipeline.transform_data()
    insights = data_pipeline.load_insights()
    assert insights is not None
    assert 'total_revenue' in insights
    assert 'avg_satisfaction' in insights

def test_report_generator(mock_pipeline, automation_config):
    """Test the AutomatedReportGenerator."""
    reporter = AutomatedReportGenerator(mock_pipeline, automation_config)
    report_text = reporter.generate_daily_summary()

    assert report_text is not None
    assert "CODE & CUISINE - AUTOMATED DAILY BUSINESS INTELLIGENCE REPORT" in report_text
    assert "Test Vendor" in report_text
    assert "Low Revenue Alert" in report_text
    
    # Check if the report file was created
    report_dir = Path(automation_config.get('output_paths', 'reports'))
    report_files = list(report_dir.glob("daily_report_*.txt"))
    assert len(report_files) > 0
    # Clean up the created report file
    for f in report_files:
        f.unlink()
