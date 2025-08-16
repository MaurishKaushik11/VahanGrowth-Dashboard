import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import locale
from typing import Union, Optional

def format_number(number: Union[int, float], format_type: str = 'compact') -> str:
    """
    Format numbers for display in the dashboard
    
    Args:
        number: The number to format
        format_type: 'compact' for abbreviated (1.2M), 'full' for comma-separated
    
    Returns:
        Formatted string representation of the number
    """
    try:
        if pd.isna(number) or number == 0:
            return "0"
        
        if format_type == 'compact':
            if abs(number) >= 1_000_000_000:
                return f"{number / 1_000_000_000:.1f}B"
            elif abs(number) >= 1_000_000:
                return f"{number / 1_000_000:.1f}M"
            elif abs(number) >= 1_000:
                return f"{number / 1_000:.1f}K"
            else:
                return f"{number:,.0f}"
        else:  # full format
            return f"{number:,.0f}"
    
    except Exception:
        return str(number)

def calculate_growth_rate(current: float, previous: float) -> float:
    """
    Calculate growth rate between two values
    
    Args:
        current: Current period value
        previous: Previous period value
    
    Returns:
        Growth rate as percentage
    """
    try:
        if previous == 0 or pd.isna(previous) or pd.isna(current):
            return 0.0
        
        growth_rate = ((current - previous) / previous) * 100
        return round(growth_rate, 2)
    
    except Exception:
        return 0.0

def format_percentage(value: float, decimal_places: int = 1) -> str:
    """
    Format percentage values for display
    
    Args:
        value: Percentage value
        decimal_places: Number of decimal places to show
    
    Returns:
        Formatted percentage string
    """
    try:
        if pd.isna(value):
            return "0.0%"
        
        return f"{value:.{decimal_places}f}%"
    
    except Exception:
        return "0.0%"

def get_date_range_options() -> dict:
    """
    Get predefined date range options for filters
    
    Returns:
        Dictionary of date range options
    """
    today = datetime.now()
    
    return {
        "Last 30 Days": (today - timedelta(days=30), today),
        "Last 3 Months": (today - timedelta(days=90), today),
        "Last 6 Months": (today - timedelta(days=180), today),
        "Last Year": (today - timedelta(days=365), today),
        "Last 2 Years": (today - timedelta(days=730), today),
        "All Time": None
    }

def validate_data_quality(df: pd.DataFrame) -> dict:
    """
    Validate data quality and return quality metrics
    
    Args:
        df: DataFrame to validate
    
    Returns:
        Dictionary containing quality metrics
    """
    try:
        if df is None or len(df) == 0:
            return {
                'status': 'failed',
                'message': 'No data available',
                'metrics': {}
            }
        
        metrics = {
            'total_records': len(df),
            'missing_values': df.isnull().sum().to_dict(),
            'duplicate_records': df.duplicated().sum(),
            'date_range': {
                'start': df['date'].min() if 'date' in df.columns else None,
                'end': df['date'].max() if 'date' in df.columns else None
            },
            'unique_manufacturers': df['manufacturer'].nunique() if 'manufacturer' in df.columns else 0,
            'unique_categories': df['vehicle_category'].nunique() if 'vehicle_category' in df.columns else 0
        }
        
        # Calculate data quality score
        quality_score = 100
        
        # Penalize for missing values
        if 'registrations' in df.columns:
            missing_registrations = df['registrations'].isnull().sum()
            quality_score -= (missing_registrations / len(df)) * 30
        
        # Penalize for duplicates
        duplicate_ratio = metrics['duplicate_records'] / len(df)
        quality_score -= duplicate_ratio * 20
        
        # Penalize for limited diversity
        if metrics['unique_manufacturers'] < 3:
            quality_score -= 15
        
        if metrics['unique_categories'] < 2:
            quality_score -= 10
        
        quality_score = max(0, quality_score)
        
        status = 'excellent' if quality_score >= 90 else 'good' if quality_score >= 70 else 'poor'
        
        return {
            'status': status,
            'score': round(quality_score, 1),
            'metrics': metrics,
            'message': f"Data quality is {status} ({quality_score:.1f}/100)"
        }
    
    except Exception as e:
        return {
            'status': 'error',
            'message': f"Error validating data: {str(e)}",
            'metrics': {}
        }

def create_time_periods(df: pd.DataFrame, period_type: str = 'monthly') -> pd.DataFrame:
    """
    Create time period aggregations for analysis
    
    Args:
        df: DataFrame with date column
        period_type: 'monthly', 'quarterly', or 'yearly'
    
    Returns:
        DataFrame aggregated by time periods
    """
    try:
        if 'date' not in df.columns:
            raise ValueError("DataFrame must contain 'date' column")
        
        df = df.copy()
        df['date'] = pd.to_datetime(df['date'])
        
        if period_type == 'monthly':
            df['period'] = df['date'].dt.to_period('M')
        elif period_type == 'quarterly':
            df['period'] = df['date'].dt.to_period('Q')
        elif period_type == 'yearly':
            df['period'] = df['date'].dt.to_period('Y')
        else:
            raise ValueError("period_type must be 'monthly', 'quarterly', or 'yearly'")
        
        # Aggregate by period
        aggregated = df.groupby(['period', 'vehicle_category', 'manufacturer']).agg({
            'registrations': 'sum'
        }).reset_index()
        
        return aggregated
    
    except Exception as e:
        raise Exception(f"Error creating time periods: {str(e)}")

def calculate_market_share(df: pd.DataFrame, group_by: str = 'manufacturer') -> pd.DataFrame:
    """
    Calculate market share for different groupings
    
    Args:
        df: DataFrame with registrations data
        group_by: Column to group by for market share calculation
    
    Returns:
        DataFrame with market share calculations
    """
    try:
        if group_by not in df.columns:
            raise ValueError(f"Column '{group_by}' not found in DataFrame")
        
        if 'registrations' not in df.columns:
            raise ValueError("DataFrame must contain 'registrations' column")
        
        # Calculate total registrations
        total_registrations = df['registrations'].sum()
        
        # Calculate market share by group
        market_share = df.groupby(group_by)['registrations'].sum().reset_index()
        market_share['market_share_percent'] = (market_share['registrations'] / total_registrations) * 100
        market_share = market_share.sort_values('market_share_percent', ascending=False)
        
        return market_share
    
    except Exception as e:
        raise Exception(f"Error calculating market share: {str(e)}")

def detect_anomalies(df: pd.DataFrame, column: str = 'registrations', method: str = 'iqr') -> pd.DataFrame:
    """
    Detect anomalies in the data
    
    Args:
        df: DataFrame to analyze
        column: Column to check for anomalies
        method: 'iqr' or 'zscore' method
    
    Returns:
        DataFrame with anomaly flags
    """
    try:
        if column not in df.columns:
            raise ValueError(f"Column '{column}' not found in DataFrame")
        
        df = df.copy()
        
        if method == 'iqr':
            Q1 = df[column].quantile(0.25)
            Q3 = df[column].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            
            df['is_anomaly'] = (df[column] < lower_bound) | (df[column] > upper_bound)
        
        elif method == 'zscore':
            mean = df[column].mean()
            std = df[column].std()
            z_scores = np.abs((df[column] - mean) / std)
            
            df['is_anomaly'] = z_scores > 3
        
        else:
            raise ValueError("method must be 'iqr' or 'zscore'")
        
        return df
    
    except Exception as e:
        raise Exception(f"Error detecting anomalies: {str(e)}")

def generate_summary_stats(df: pd.DataFrame) -> dict:
    """
    Generate summary statistics for the dataset
    
    Args:
        df: DataFrame to analyze
    
    Returns:
        Dictionary containing summary statistics
    """
    try:
        if df is None or len(df) == 0:
            return {}
        
        stats = {
            'total_records': len(df),
            'date_range': {
                'start': df['date'].min().strftime('%Y-%m-%d') if 'date' in df.columns else 'N/A',
                'end': df['date'].max().strftime('%Y-%m-%d') if 'date' in df.columns else 'N/A'
            },
            'registrations': {
                'total': df['registrations'].sum() if 'registrations' in df.columns else 0,
                'average': df['registrations'].mean() if 'registrations' in df.columns else 0,
                'median': df['registrations'].median() if 'registrations' in df.columns else 0,
                'max': df['registrations'].max() if 'registrations' in df.columns else 0,
                'min': df['registrations'].min() if 'registrations' in df.columns else 0
            },
            'categories': {
                'unique_count': df['vehicle_category'].nunique() if 'vehicle_category' in df.columns else 0,
                'list': df['vehicle_category'].unique().tolist() if 'vehicle_category' in df.columns else []
            },
            'manufacturers': {
                'unique_count': df['manufacturer'].nunique() if 'manufacturer' in df.columns else 0,
                'list': df['manufacturer'].unique().tolist() if 'manufacturer' in df.columns else []
            },
            'states': {
                'unique_count': df['state'].nunique() if 'state' in df.columns else 0,
                'list': df['state'].unique().tolist() if 'state' in df.columns else []
            }
        }
        
        return stats
    
    except Exception as e:
        return {'error': f"Error generating summary stats: {str(e)}"}

def export_data_to_csv(df: pd.DataFrame, filename: Optional[str] = None) -> str:
    """
    Export DataFrame to CSV format
    
    Args:
        df: DataFrame to export
        filename: Optional filename
    
    Returns:
        CSV string content
    """
    try:
        if filename is None:
            filename = f"vehicle_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        csv_content = df.to_csv(index=False)
        return csv_content
    
    except Exception as e:
        raise Exception(f"Error exporting data: {str(e)}")

# Color schemes for consistent visualization
CHART_COLORS = {
    'primary': '#007bff',
    'success': '#28a745',
    'warning': '#ffc107',
    'danger': '#dc3545',
    'info': '#17a2b8',
    'secondary': '#6c757d'
}

VEHICLE_CATEGORY_COLORS = {
    '2W': '#007bff',  # Blue
    '3W': '#28a745',  # Green
    '4W': '#dc3545'   # Red
}

def get_color_palette(n_colors: int) -> list:
    """
    Get a color palette for charts
    
    Args:
        n_colors: Number of colors needed
    
    Returns:
        List of color codes
    """
    base_colors = ['#007bff', '#28a745', '#dc3545', '#ffc107', '#17a2b8', '#6c757d', '#fd7e14', '#6610f2']
    
    if n_colors <= len(base_colors):
        return base_colors[:n_colors]
    else:
        # Generate additional colors using a color palette
        import colorsys
        additional_colors = []
        for i in range(n_colors - len(base_colors)):
            hue = i / (n_colors - len(base_colors))
            rgb = colorsys.hsv_to_rgb(hue, 0.7, 0.9)
            hex_color = '#%02x%02x%02x' % tuple(int(c * 255) for c in rgb)
            additional_colors.append(hex_color)
        
        return base_colors + additional_colors

def test_utils():
    """Test function for utility functions"""
    print("Testing utility functions...")
    
    # Test number formatting
    print(f"Format 1234567: {format_number(1234567)}")
    print(f"Format 1234567 (full): {format_number(1234567, 'full')}")
    
    # Test growth rate calculation
    growth = calculate_growth_rate(1200, 1000)
    print(f"Growth rate (1000 to 1200): {growth}%")
    
    # Test percentage formatting
    print(f"Format percentage: {format_percentage(15.678)}")
    
    print("Utility functions test completed!")

if __name__ == "__main__":
    test_utils()
