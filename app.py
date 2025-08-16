import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import numpy as np
from data_collector import VahanDataCollector
from data_processor import DataProcessor
from utils import format_number, calculate_growth_rate

# Page configuration
st.set_page_config(
    page_title="Vehicle Registration Analytics Dashboard",
    page_icon="🚗",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom CSS for investor-friendly styling
st.markdown("""
<style>
.metric-card {
    background-color: #f8f9fa;
    padding: 1rem;
    border-radius: 0.5rem;
    border-left: 4px solid #007bff;
}
.growth-positive {
    color: #28a745;
}
.growth-negative {
    color: #dc3545;
}
</style>
""", unsafe_allow_html=True)

@st.cache_data(ttl=3600)  # Cache for 1 hour
def load_data():
    """Load and cache vehicle registration data"""
    try:
        collector = VahanDataCollector()
        processor = DataProcessor()
        
        # Collect data from Vahan portal
        with st.spinner("Collecting data from Vahan Portal..."):
            raw_data = collector.collect_data()
        
        # Process the data
        with st.spinner("Processing vehicle registration data..."):
            processed_data = processor.process_data(raw_data)
        
        return processed_data
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        return None

def main():
    st.title("🚗 Vehicle Registration Analytics Dashboard")
    st.markdown("**Investor-focused insights into vehicle registration trends**")
    
    # Load data
    data = load_data()
    
    if data is None:
        st.error("Unable to load data. Please check your connection and try again.")
        st.stop()
    
    # Sidebar filters
    st.sidebar.header("📊 Filters")
    
    # Date range selection
    if 'date' in data.columns:
        min_date = pd.to_datetime(data['date']).min()
        max_date = pd.to_datetime(data['date']).max()
        
        date_range = st.sidebar.date_input(
            "Select Date Range",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date
        )
    else:
        st.sidebar.warning("Date information not available in data")
        date_range = None
    
    # Vehicle category filter
    if 'vehicle_category' in data.columns:
        vehicle_categories = ['All'] + list(data['vehicle_category'].unique())
        selected_category = st.sidebar.selectbox(
            "Vehicle Category",
            vehicle_categories,
            index=0
        )
    else:
        selected_category = 'All'
        st.sidebar.warning("Vehicle category information not available")
    
    # Manufacturer filter
    if 'manufacturer' in data.columns:
        manufacturers = ['All'] + list(data['manufacturer'].unique())
        selected_manufacturer = st.sidebar.selectbox(
            "Manufacturer",
            manufacturers,
            index=0
        )
    else:
        selected_manufacturer = 'All'
        st.sidebar.warning("Manufacturer information not available")
    
    # Filter data based on selections
    filtered_data = data.copy()
    
    if date_range and len(date_range) == 2:
        filtered_data = filtered_data[
            (pd.to_datetime(filtered_data['date']) >= pd.to_datetime(date_range[0])) &
            (pd.to_datetime(filtered_data['date']) <= pd.to_datetime(date_range[1]))
        ]
    
    if selected_category != 'All' and 'vehicle_category' in filtered_data.columns:
        filtered_data = filtered_data[filtered_data['vehicle_category'] == selected_category]
    
    if selected_manufacturer != 'All' and 'manufacturer' in filtered_data.columns:
        filtered_data = filtered_data[filtered_data['manufacturer'] == selected_manufacturer]
    
    # Key Metrics Row
    st.header("📈 Key Performance Indicators")
    
    col1, col2, col3, col4 = st.columns(4)
    
    try:
        if not isinstance(filtered_data, pd.DataFrame):
            st.error("Data format error. Please refresh the page.")
            return
            
        processor = DataProcessor()
        
        # Calculate metrics with context-aware labels
        total_registrations = filtered_data['registrations'].sum() if 'registrations' in filtered_data.columns else 0
        
        # Show different growth metrics based on what's selected
        if selected_manufacturer != 'All' and selected_category != 'All':
            yoy_growth = processor.calculate_yoy_growth(filtered_data)
            qoq_growth = processor.calculate_qoq_growth(filtered_data)
            growth_context = f"{selected_manufacturer} - {selected_category}"
        elif selected_manufacturer != 'All':
            yoy_growth = processor.calculate_yoy_growth(filtered_data)
            qoq_growth = processor.calculate_qoq_growth(filtered_data)
            growth_context = f"{selected_manufacturer}"
        elif selected_category != 'All':
            yoy_growth = processor.calculate_yoy_growth(filtered_data)
            qoq_growth = processor.calculate_qoq_growth(filtered_data)
            growth_context = f"{selected_category} Category"
        else:
            yoy_growth = processor.calculate_yoy_growth(filtered_data)
            qoq_growth = processor.calculate_qoq_growth(filtered_data)
            growth_context = "Overall Market"
        
        avg_monthly_growth = processor.calculate_monthly_growth_rate(filtered_data)
        
        with col1:
            st.metric(
                "Total Registrations",
                format_number(total_registrations),
                delta=None
            )
        
        with col2:
            yoy_color = "normal" if yoy_growth >= 0 else "inverse"
            st.metric(
                f"YoY Growth ({growth_context})",
                f"{yoy_growth:.1f}%",
                delta=f"{yoy_growth:.1f}%",
                delta_color=yoy_color
            )
        
        with col3:
            qoq_color = "normal" if qoq_growth >= 0 else "inverse"
            st.metric(
                f"QoQ Growth ({growth_context})",
                f"{qoq_growth:.1f}%",
                delta=f"{qoq_growth:.1f}%",
                delta_color=qoq_color
            )
        
        with col4:
            avg_color = "normal" if avg_monthly_growth >= 0 else "inverse"
            st.metric(
                "Avg Monthly Growth",
                f"{avg_monthly_growth:.1f}%",
                delta=f"{avg_monthly_growth:.1f}%",
                delta_color=avg_color
            )
    
    except Exception as e:
        st.error(f"Error calculating metrics: {str(e)}")
    
    # Charts Section
    st.header("📊 Growth Trends Analysis")
    
    # YoY and QoQ Growth Chart
    if len(filtered_data) > 0:
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Year-over-Year Growth Trend")
            try:
                yoy_data = processor.get_yoy_trend_data(filtered_data)
                if len(yoy_data) > 0:
                    fig = px.line(
                        yoy_data,
                        x='period',
                        y='yoy_growth',
                        title="YoY Growth Rate",
                        labels={'yoy_growth': 'Growth Rate (%)', 'period': 'Period'}
                    )
                    fig.update_traces(line_color='#007bff')
                    fig.add_hline(y=0, line_dash="dash", line_color="red")
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.info("Insufficient data for YoY analysis")
            except Exception as e:
                st.error(f"Error generating YoY chart: {str(e)}")
        
        with col2:
            st.subheader("Quarter-over-Quarter Growth Trend")
            try:
                qoq_data = processor.get_qoq_trend_data(filtered_data)
                if len(qoq_data) > 0:
                    fig = px.line(
                        qoq_data,
                        x='period',
                        y='qoq_growth',
                        title="QoQ Growth Rate",
                        labels={'qoq_growth': 'Growth Rate (%)', 'period': 'Period'}
                    )
                    fig.update_traces(line_color='#28a745')
                    fig.add_hline(y=0, line_dash="dash", line_color="red")
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.info("Insufficient data for QoQ analysis")
            except Exception as e:
                st.error(f"Error generating QoQ chart: {str(e)}")
    
    # Vehicle Category Analysis
    if 'vehicle_category' in filtered_data.columns and selected_category == 'All':
        st.subheader("Vehicle Category Performance")
        try:
            category_data = processor.get_category_performance(filtered_data)
            if len(category_data) > 0:
                fig = px.bar(
                    category_data,
                    x='category',
                    y='total_registrations',
                    title="Registrations by Vehicle Category",
                    labels={'total_registrations': 'Total Registrations', 'category': 'Vehicle Category'}
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No category data available")
        except Exception as e:
            st.error(f"Error generating category chart: {str(e)}")
    
    # Manufacturer Analysis with Growth Rates
    if 'manufacturer' in filtered_data.columns and selected_manufacturer == 'All':
        st.subheader("Top Manufacturers Performance")
        try:
            manufacturer_data = processor.get_top_manufacturers(filtered_data, top_n=10)
            if len(manufacturer_data) > 0:
                fig = px.bar(
                    manufacturer_data,
                    x='total_registrations',
                    y='manufacturer',
                    orientation='h',
                    title="Top 10 Manufacturers by Registrations",
                    labels={'total_registrations': 'Total Registrations', 'manufacturer': 'Manufacturer'}
                )
                st.plotly_chart(fig, use_container_width=True)
                
                # Show growth comparison when all manufacturers are displayed
                st.subheader("Manufacturer Growth Comparison")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.write("**YoY Growth by Manufacturer:**")
                    yoy_by_manufacturer = processor.calculate_yoy_growth_by_group(filtered_data, 'manufacturer')
                    for manufacturer, growth in sorted(yoy_by_manufacturer.items(), key=lambda x: x[1], reverse=True)[:8]:
                        color = "🟢" if growth >= 0 else "🔴"
                        st.write(f"{color} {manufacturer}: {growth:.1f}%")
                
                with col2:
                    st.write("**QoQ Growth by Manufacturer:**")
                    qoq_by_manufacturer = processor.calculate_qoq_growth_by_group(filtered_data, 'manufacturer')
                    for manufacturer, growth in sorted(qoq_by_manufacturer.items(), key=lambda x: x[1], reverse=True)[:8]:
                        color = "🟢" if growth >= 0 else "🔴"
                        st.write(f"{color} {manufacturer}: {growth:.1f}%")
            else:
                st.info("No manufacturer data available")
        except Exception as e:
            st.error(f"Error generating manufacturer analysis: {str(e)}")
    
    # Category Growth Comparison
    if 'vehicle_category' in filtered_data.columns and selected_category == 'All':
        st.subheader("Vehicle Category Growth Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**YoY Growth by Category:**")
            try:
                yoy_by_category = processor.calculate_yoy_growth_by_group(filtered_data, 'vehicle_category')
                for category, growth in sorted(yoy_by_category.items(), key=lambda x: x[1], reverse=True):
                    color = "🟢" if growth >= 0 else "🔴"
                    st.write(f"{color} {category}: {growth:.1f}%")
            except Exception as e:
                st.write("Unable to calculate category YoY growth")
        
        with col2:
            st.write("**QoQ Growth by Category:**")
            try:
                qoq_by_category = processor.calculate_qoq_growth_by_group(filtered_data, 'vehicle_category')
                for category, growth in sorted(qoq_by_category.items(), key=lambda x: x[1], reverse=True):
                    color = "🟢" if growth >= 0 else "🔴"
                    st.write(f"{color} {category}: {growth:.1f}%")
            except Exception as e:
                st.write("Unable to calculate category QoQ growth")
    
    # Investment Insights
    st.header("💡 Investment Insights")
    
    try:
        insights = processor.generate_investment_insights(filtered_data)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Market Trends")
            for insight in insights.get('trends', []):
                st.write(f"• {insight}")
        
        with col2:
            st.subheader("Growth Opportunities")
            for opportunity in insights.get('opportunities', []):
                st.write(f"• {opportunity}")
        
        # Risk Analysis
        st.subheader("Risk Factors")
        for risk in insights.get('risks', []):
            st.write(f"⚠️ {risk}")
            
    except Exception as e:
        st.error(f"Error generating insights: {str(e)}")
    
    # Data Export
    st.header("📥 Data Export")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Export Filtered Data as CSV"):
            csv = filtered_data.to_csv(index=False)
            st.download_button(
                label="Download CSV",
                data=csv,
                file_name=f"vehicle_data_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )
    
    with col2:
        if st.button("Refresh Data"):
            st.cache_data.clear()
            st.rerun()
            
    # Add explanation about dynamic growth rates
    st.info("""
    💡 **How Growth Rates Work**: The YoY and QoQ growth rates shown above change dynamically based on your filter selections:
    - **Overall Market**: When no filters are applied, shows combined growth across all manufacturers and categories
    - **Specific Manufacturer**: When you select a manufacturer, shows growth rates specific to that brand
    - **Specific Category**: When you select a vehicle category (2W/3W/4W), shows growth for that segment only
    - **Combined Filters**: When both manufacturer and category are selected, shows highly specific growth rates
    
    Try changing the filters in the sidebar to see how different manufacturers and vehicle categories perform differently!
    """)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    **Data Source:** Vahan Portal (vahan.parivahan.gov.in)  
    **Last Updated:** Data is cached for 1 hour for optimal performance  
    **Note:** This dashboard is designed for investment analysis and strategic decision-making
    """)

if __name__ == "__main__":
    main()

st.markdown("""
<style>
.block-container { max-width: 1100px; margin: 0 auto; }
</style>
""", unsafe_allow_html=True)
