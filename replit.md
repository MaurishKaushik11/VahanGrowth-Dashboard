# Vehicle Registration Analytics Dashboard

## Overview

This is an investor-focused analytics dashboard that tracks vehicle registration trends using data from India's Vahan Portal. The application provides comprehensive Year-over-Year (YoY) and Quarter-over-Quarter (QoQ) growth analysis for different vehicle categories (2W, 3W, 4W) to support investment decision-making. The system automates data collection from the government portal, processes registration data, and presents interactive visualizations with AI-powered investment insights.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Framework**: Streamlit web application with custom CSS styling
- **Layout**: Wide layout with expandable sidebar for filtering
- **Caching Strategy**: 1-hour TTL caching for data loading to optimize performance
- **Visualization**: Plotly Express and Plotly Graph Objects for interactive charts
- **Styling**: Custom CSS with investor-friendly design patterns including metric cards and color-coded growth indicators

### Backend Architecture
- **Data Collection Layer**: `VahanDataCollector` class handles web scraping from vahan.parivahan.gov.in
- **Data Processing Layer**: `DataProcessor` class manages data cleaning, standardization, and calculated field generation
- **Utilities Layer**: Helper functions for number formatting and growth rate calculations
- **Session Management**: Requests session with proper headers for web scraping

### Data Flow
- **Collection**: Multi-strategy approach for data collection (dashboard scraping, public reports)
- **Processing**: Date processing, data cleaning, calculated field generation, and sorting
- **Presentation**: Cached data serving with interactive filtering capabilities

### Performance Optimizations
- **Data Caching**: Streamlit cache with 1-hour TTL to reduce API calls
- **Lazy Loading**: Data collection triggered only when needed
- **Session Reuse**: Persistent HTTP sessions for efficient web scraping

## External Dependencies

### Core Libraries
- **streamlit**: Web application framework for dashboard interface
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing for calculations
- **plotly**: Interactive visualization library (express and graph_objects)

### Web Scraping Dependencies
- **requests**: HTTP library for API calls and web scraping
- **beautifulsoup4**: HTML parsing for data extraction
- **trafilatura**: Content extraction from web pages

### Data Source
- **Vahan Portal**: Primary data source at vahan.parivahan.gov.in/vahan4dashboard
- **Government API**: Real-time vehicle registration data from Indian transport authority

### Development Tools
- **logging**: Built-in Python logging for debugging and monitoring
- **datetime**: Date and time handling for temporal analysis
- **urllib.parse**: URL manipulation for web scraping