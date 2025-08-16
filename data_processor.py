import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import logging
from typing import Dict, List, Tuple

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DataProcessor:
    """
    Processes vehicle registration data for analytics and insights
    """
    
    def __init__(self):
        self.processed_data = None
    
    def process_data(self, raw_data: pd.DataFrame) -> pd.DataFrame:
        """
        Main processing function to clean and structure the data
        """
        try:
            logger.info("Starting data processing...")
            
            if raw_data is None or len(raw_data) == 0:
                raise ValueError("No data provided for processing")
            
            # Make a copy to avoid modifying original data
            df = raw_data.copy()
            
            # Data cleaning and standardization
            df = self._clean_data(df)
            
            # Date processing
            df = self._process_dates(df)
            
            # Add calculated fields
            df = self._add_calculated_fields(df)
            
            # Sort by date
            df = df.sort_values('date')
            
            self.processed_data = df
            logger.info(f"Data processing completed. Processed {len(df)} records")
            
            return df
            
        except Exception as e:
            logger.error(f"Data processing failed: {str(e)}")
            raise Exception(f"Failed to process data: {str(e)}")
    
    def _clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Clean and standardize the data"""
        try:
            # Remove duplicates
            df = df.drop_duplicates()
            
            # Standardize column names
            df.columns = df.columns.str.lower().str.strip()
            
            # Handle missing values
            df['registrations'] = pd.to_numeric(df['registrations'], errors='coerce').fillna(0)
            df['vehicle_category'] = df['vehicle_category'].fillna('Unknown')
            df['manufacturer'] = df['manufacturer'].fillna('Others')
            df['state'] = df['state'].fillna('Unknown')
            
            # Remove records with zero registrations
            df = df[df['registrations'] > 0]
            
            # Standardize vehicle categories
            df['vehicle_category'] = df['vehicle_category'].str.upper()
            df['vehicle_category'] = df['vehicle_category'].replace({
                'TWO WHEELER': '2W',
                'THREE WHEELER': '3W',
                'FOUR WHEELER': '4W',
                'TWOWHEELER': '2W',
                'THREEWHEELER': '3W',
                'FOURWHEELER': '4W'
            })
            
            return df
            
        except Exception as e:
            logger.error(f"Data cleaning failed: {str(e)}")
            raise
    
    def _process_dates(self, df: pd.DataFrame) -> pd.DataFrame:
        """Process and standardize date fields"""
        try:
            # Convert date column to datetime
            df['date'] = pd.to_datetime(df['date'], errors='coerce')
            
            # Remove records with invalid dates
            df = df.dropna(subset=['date'])
            
            # Add time-based columns for analysis
            df['year'] = df['date'].dt.year
            df['quarter'] = df['date'].dt.quarter
            df['month'] = df['date'].dt.month
            df['year_quarter'] = df['year'].astype(str) + '-Q' + df['quarter'].astype(str)
            df['year_month'] = df['date'].dt.to_period('M')
            
            return df
            
        except Exception as e:
            logger.error(f"Date processing failed: {str(e)}")
            raise
    
    def _add_calculated_fields(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add calculated fields for analysis"""
        try:
            # Add rolling averages
            df = df.sort_values(['manufacturer', 'vehicle_category', 'state', 'date'])
            
            # Calculate 3-month rolling average
            df['rolling_avg_3m'] = df.groupby(['manufacturer', 'vehicle_category', 'state'])['registrations'].rolling(window=3, min_periods=1).mean().reset_index(level=[0,1,2], drop=True)
            
            # Calculate market share within each category
            monthly_totals = df.groupby(['year_month', 'vehicle_category'])['registrations'].sum().reset_index()
            monthly_totals.columns = ['year_month', 'vehicle_category', 'category_total']
            
            df = df.merge(monthly_totals, on=['year_month', 'vehicle_category'], how='left')
            df['market_share'] = (df['registrations'] / df['category_total'] * 100).fillna(0)
            
            return df
            
        except Exception as e:
            logger.error(f"Calculated fields processing failed: {str(e)}")
            raise
    
    def calculate_yoy_growth(self, df: pd.DataFrame) -> float:
        """Calculate Year-over-Year growth rate"""
        try:
            if len(df) == 0:
                return 0.0
            
            # Group by year and sum registrations
            yearly_data = df.groupby('year')['registrations'].sum().sort_index()
            
            if len(yearly_data) < 2:
                return 0.0
            
            # Calculate YoY growth between latest two years
            latest_year = yearly_data.iloc[-1]
            previous_year = yearly_data.iloc[-2]
            
            if previous_year == 0:
                return 0.0
            
            yoy_growth = ((latest_year - previous_year) / previous_year) * 100
            return round(yoy_growth, 2)
            
        except Exception as e:
            logger.error(f"YoY calculation failed: {str(e)}")
            return 0.0
    
    def calculate_yoy_growth_by_group(self, df: pd.DataFrame, group_by: str = None) -> Dict:
        """Calculate YoY growth by manufacturer or category"""
        try:
            if len(df) == 0:
                return {}
            
            if group_by and group_by in df.columns:
                # Calculate YoY for each group
                result = {}
                for group_value in df[group_by].unique():
                    group_data = df[df[group_by] == group_value]
                    yearly_data = group_data.groupby('year')['registrations'].sum().sort_index()
                    
                    if len(yearly_data) >= 2:
                        latest = yearly_data.iloc[-1]
                        previous = yearly_data.iloc[-2]
                        if previous > 0:
                            growth = ((latest - previous) / previous) * 100
                            result[group_value] = round(growth, 2)
                        else:
                            result[group_value] = 0.0
                    else:
                        result[group_value] = 0.0
                
                return result
            else:
                # Overall YoY growth
                return {'Overall': self.calculate_yoy_growth(df)}
                
        except Exception as e:
            logger.error(f"YoY by group calculation failed: {str(e)}")
            return {}
    
    def calculate_qoq_growth(self, df: pd.DataFrame) -> float:
        """Calculate Quarter-over-Quarter growth rate"""
        try:
            if len(df) == 0:
                return 0.0
            
            # Group by year-quarter and sum registrations
            quarterly_data = df.groupby(['year', 'quarter'])['registrations'].sum().reset_index()
            quarterly_data['year_quarter'] = quarterly_data['year'].astype(str) + '-Q' + quarterly_data['quarter'].astype(str)
            quarterly_data = quarterly_data.sort_values(['year', 'quarter'])
            
            if len(quarterly_data) < 2:
                return 0.0
            
            # Calculate QoQ growth between latest two quarters
            latest_quarter = quarterly_data['registrations'].iloc[-1]
            previous_quarter = quarterly_data['registrations'].iloc[-2]
            
            if previous_quarter == 0:
                return 0.0
            
            qoq_growth = ((latest_quarter - previous_quarter) / previous_quarter) * 100
            return round(qoq_growth, 2)
            
        except Exception as e:
            logger.error(f"QoQ calculation failed: {str(e)}")
            return 0.0
    
    def calculate_qoq_growth_by_group(self, df: pd.DataFrame, group_by: str = None) -> Dict:
        """Calculate QoQ growth by manufacturer or category"""
        try:
            if len(df) == 0:
                return {}
            
            if group_by and group_by in df.columns:
                # Calculate QoQ for each group
                result = {}
                for group_value in df[group_by].unique():
                    group_data = df[df[group_by] == group_value]
                    quarterly_data = group_data.groupby(['year', 'quarter'])['registrations'].sum().reset_index()
                    quarterly_data = quarterly_data.sort_values(['year', 'quarter'])
                    
                    if len(quarterly_data) >= 2:
                        latest = quarterly_data['registrations'].iloc[-1]
                        previous = quarterly_data['registrations'].iloc[-2]
                        if previous > 0:
                            growth = ((latest - previous) / previous) * 100
                            result[group_value] = round(growth, 2)
                        else:
                            result[group_value] = 0.0
                    else:
                        result[group_value] = 0.0
                
                return result
            else:
                # Overall QoQ growth
                return {'Overall': self.calculate_qoq_growth(df)}
                
        except Exception as e:
            logger.error(f"QoQ by group calculation failed: {str(e)}")
            return {}
    
    def calculate_monthly_growth_rate(self, df: pd.DataFrame) -> float:
        """Calculate average monthly growth rate"""
        try:
            if len(df) == 0:
                return 0.0
            
            # Group by month and calculate monthly totals
            monthly_data = df.groupby('year_month')['registrations'].sum().sort_index()
            
            if len(monthly_data) < 2:
                return 0.0
            
            # Calculate month-over-month growth rates
            monthly_growth_rates = []
            for i in range(1, len(monthly_data)):
                current = monthly_data.iloc[i]
                previous = monthly_data.iloc[i-1]
                
                if previous > 0:
                    growth_rate = ((current - previous) / previous) * 100
                    monthly_growth_rates.append(growth_rate)
            
            if not monthly_growth_rates:
                return 0.0
            
            return round(np.mean(monthly_growth_rates), 2)
            
        except Exception as e:
            logger.error(f"Monthly growth calculation failed: {str(e)}")
            return 0.0
    
    def get_yoy_trend_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Get YoY trend data for visualization"""
        try:
            if len(df) == 0:
                return pd.DataFrame()
            
            # Group by year and calculate YoY growth
            yearly_data = df.groupby('year')['registrations'].sum().sort_index()
            
            yoy_trends = []
            for i in range(1, len(yearly_data)):
                year = yearly_data.index[i]
                current = yearly_data.iloc[i]
                previous = yearly_data.iloc[i-1]
                
                if previous > 0:
                    yoy_growth = ((current - previous) / previous) * 100
                    yoy_trends.append({
                        'period': str(year),
                        'yoy_growth': round(yoy_growth, 2),
                        'registrations': current
                    })
            
            return pd.DataFrame(yoy_trends)
            
        except Exception as e:
            logger.error(f"YoY trend data calculation failed: {str(e)}")
            return pd.DataFrame()
    
    def get_qoq_trend_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Get QoQ trend data for visualization"""
        try:
            if len(df) == 0:
                return pd.DataFrame()
            
            # Group by quarter and calculate QoQ growth
            quarterly_data = df.groupby(['year', 'quarter'])['registrations'].sum().reset_index()
            quarterly_data['year_quarter'] = quarterly_data['year'].astype(str) + '-Q' + quarterly_data['quarter'].astype(str)
            quarterly_data = quarterly_data.sort_values(['year', 'quarter'])
            
            qoq_trends = []
            for i in range(1, len(quarterly_data)):
                period = quarterly_data['year_quarter'].iloc[i]
                current = quarterly_data['registrations'].iloc[i]
                previous = quarterly_data['registrations'].iloc[i-1]
                
                if previous > 0:
                    qoq_growth = ((current - previous) / previous) * 100
                    qoq_trends.append({
                        'period': period,
                        'qoq_growth': round(qoq_growth, 2),
                        'registrations': current
                    })
            
            return pd.DataFrame(qoq_trends)
            
        except Exception as e:
            logger.error(f"QoQ trend data calculation failed: {str(e)}")
            return pd.DataFrame()
    
    def get_category_performance(self, df: pd.DataFrame) -> pd.DataFrame:
        """Get performance data by vehicle category"""
        try:
            if len(df) == 0:
                return pd.DataFrame()
            
            category_performance = df.groupby('vehicle_category').agg({
                'registrations': ['sum', 'mean'],
                'market_share': 'mean'
            }).round(2)
            
            category_performance.columns = ['total_registrations', 'avg_registrations', 'avg_market_share']
            category_performance = category_performance.reset_index()
            category_performance.columns = ['category', 'total_registrations', 'avg_registrations', 'avg_market_share']
            
            return category_performance.sort_values('total_registrations', ascending=False)
            
        except Exception as e:
            logger.error(f"Category performance calculation failed: {str(e)}")
            return pd.DataFrame()
    
    def get_top_manufacturers(self, df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
        """Get top manufacturers by registrations"""
        try:
            if len(df) == 0:
                return pd.DataFrame()
            
            manufacturer_performance = df.groupby('manufacturer').agg({
                'registrations': 'sum',
                'market_share': 'mean'
            }).round(2)
            
            manufacturer_performance.columns = ['total_registrations', 'avg_market_share']
            manufacturer_performance = manufacturer_performance.reset_index()
            manufacturer_performance = manufacturer_performance.sort_values('total_registrations', ascending=False)
            
            return manufacturer_performance.head(top_n)
            
        except Exception as e:
            logger.error(f"Top manufacturers calculation failed: {str(e)}")
            return pd.DataFrame()
    
    def generate_investment_insights(self, df: pd.DataFrame) -> Dict[str, List[str]]:
        """Generate investment insights based on the data"""
        try:
            if len(df) == 0:
                return {'trends': [], 'opportunities': [], 'risks': []}
            
            insights = {
                'trends': [],
                'opportunities': [],
                'risks': []
            }
            
            # Market trends analysis
            yoy_growth = self.calculate_yoy_growth(df)
            qoq_growth = self.calculate_qoq_growth(df)
            
            if yoy_growth > 10:
                insights['trends'].append(f"Strong YoY growth of {yoy_growth:.1f}% indicates robust market expansion")
            elif yoy_growth < -5:
                insights['trends'].append(f"Negative YoY growth of {yoy_growth:.1f}% signals market contraction")
            else:
                insights['trends'].append(f"Moderate YoY growth of {yoy_growth:.1f}% shows stable market conditions")
            
            # Category analysis
            category_data = self.get_category_performance(df)
            if len(category_data) > 0:
                top_category = category_data.iloc[0]
                insights['trends'].append(f"{top_category['category']} segment dominates with {top_category['total_registrations']:,.0f} total registrations")
            
            # Manufacturer insights
            manufacturer_data = self.get_top_manufacturers(df, top_n=3)
            if len(manufacturer_data) > 0:
                top_manufacturer = manufacturer_data.iloc[0]
                insights['opportunities'].append(f"{top_manufacturer['manufacturer']} leads the market - potential partnership opportunity")
                
                if len(manufacturer_data) > 1:
                    second_manufacturer = manufacturer_data.iloc[1]
                    market_gap = top_manufacturer['total_registrations'] - second_manufacturer['total_registrations']
                    if market_gap > 100000:
                        insights['opportunities'].append("Significant market concentration - opportunity for new entrants")
            
            # Risk analysis
            if qoq_growth < -10:
                insights['risks'].append("Sharp quarterly decline indicates potential market instability")
            
            if len(df['manufacturer'].unique()) < 5:
                insights['risks'].append("Limited manufacturer diversity may indicate market concentration risk")
            
            # Seasonal patterns
            monthly_variance = df.groupby('month')['registrations'].sum().std()
            monthly_mean = df.groupby('month')['registrations'].sum().mean()
            if monthly_variance / monthly_mean > 0.3:
                insights['risks'].append("High seasonal volatility may impact consistent growth projections")
            
            return insights
            
        except Exception as e:
            logger.error(f"Investment insights generation failed: {str(e)}")
            return {'trends': ['Error generating insights'], 'opportunities': [], 'risks': []}

def test_processor():
    """Test function for the data processor"""
    # Create sample data for testing
    test_data = pd.DataFrame({
        'date': pd.date_range('2022-01-01', periods=24, freq='M'),
        'registrations': np.random.randint(1000, 10000, 24),
        'vehicle_category': ['2W'] * 12 + ['4W'] * 12,
        'manufacturer': ['Honda'] * 6 + ['Hero'] * 6 + ['Maruti'] * 6 + ['Hyundai'] * 6,
        'state': ['Maharashtra'] * 24
    })
    
    processor = DataProcessor()
    try:
        processed_data = processor.process_data(test_data)
        print(f"Processed {len(processed_data)} records")
        
        yoy = processor.calculate_yoy_growth(processed_data)
        qoq = processor.calculate_qoq_growth(processed_data)
        
        print(f"YoY Growth: {yoy}%")
        print(f"QoQ Growth: {qoq}%")
        
        insights = processor.generate_investment_insights(processed_data)
        print("Investment Insights:", insights)
        
        return processed_data
    except Exception as e:
        print(f"Test failed: {e}")
        return None

if __name__ == "__main__":
    test_processor()
