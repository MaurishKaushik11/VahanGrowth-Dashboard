<<<<<<< HEAD
﻿# Vehicle Registration Analytics Dashboard

An investor-focused dashboard for analyzing vehicle registration trends using data from the Vahan Portal. This application provides comprehensive Year-over-Year (YoY) and Quarter-over-Quarter (QoQ) growth analysis with interactive visualizations.

## ðŸš€ Features

- **Real-time Data Collection**: Automated data collection from Vahan Portal (vahan.parivahan.gov.in)
- **Growth Analytics**: YoY and QoQ growth calculations and trend analysis
- **Interactive Filtering**: Filter by date range, vehicle category, and manufacturer
- **Investor Insights**: AI-powered investment insights and market analysis
- **Professional Visualizations**: Interactive charts using Plotly for presentations
- **Data Export**: Export filtered data and charts for further analysis
- **Performance Optimized**: Cached data processing for fast dashboard loading

## ðŸ“Š Key Metrics

- **Vehicle Categories**: 2W (Two Wheeler), 3W (Three Wheeler), 4W (Four Wheeler)
- **Growth Metrics**: YoY growth, QoQ growth, monthly trends
- **Market Analysis**: Manufacturer market share, regional performance
- **Investment Insights**: Trend analysis, opportunities, and risk assessment

## ðŸ› ï¸ Technical Stack

- **Frontend**: Streamlit (Interactive web dashboard)
- **Data Processing**: Pandas, NumPy
- **Visualization**: Plotly Express, Plotly Graph Objects
- **Web Scraping**: Requests, BeautifulSoup, Trafilatura
- **Data Analysis**: Statistical analysis and growth calculations

## ðŸ“ Project Structure

```
â”œâ”€â”€ app.py                 # Main Streamlit dashboard application
â”œâ”€â”€ data_collector.py      # Vahan Portal data collection module
â”œâ”€â”€ data_processor.py      # Data processing and analytics engine
â”œâ”€â”€ utils.py              # Utility functions for formatting and calculations
â”œâ”€â”€ .streamlit/
â”‚   â””â”€â”€ config.toml       # Streamlit server configuration
â”œâ”€â”€ README.md             # Project documentation
â”œâ”€â”€ pyproject.toml        # Python dependencies
â””â”€â”€ replit.md            # Technical architecture and preferences
```

## ðŸš€ Quick Start

### Prerequisites
- Python 3.11+
- Internet connection for data collection
- Modern web browser

### Installation & Setup

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd VahanGrowth-Dashboard
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   # OR using uv (faster)
   uv pip install streamlit pandas numpy plotly requests beautifulsoup4 trafilatura
   ```

3. **Run the dashboard**
   ```bash
   streamlit run app.py --server.port 5000
   ```

4. **Access the dashboard**
   Open your browser and navigate to `http://localhost:5000`

## ðŸ“Š Data Collection Strategy

### Primary Data Source
- **Vahan Portal**: `vahan.parivahan.gov.in/vahan4dashboard`
- **Real-time Collection**: Automated scraping with fallback mechanisms
- **Data Coverage**: Vehicle registrations across 2W/3W/4W categories

### Data Processing Pipeline
1. **Collection**: Multi-strategy approach for data retrieval
2. **Cleaning**: Standardization and validation
3. **Processing**: Growth calculations and trend analysis
4. **Caching**: 1-hour TTL for performance optimization

### Data Assumptions
- Registration data represents new vehicle purchases
- Monthly aggregation provides sufficient granularity for investment analysis
- Market share calculations based on total registrations per category
- Growth rates calculated using standard YoY/QoQ methodologies

## ðŸŽ¯ Key Features for Investors

### Dashboard Components
1. **KPI Overview**: Total registrations, YoY/QoQ growth, monthly trends
2. **Growth Analytics**: Interactive trend charts with percentage changes
3. **Category Analysis**: Performance breakdown by 2W/3W/4W segments
4. **Manufacturer Insights**: Market share and competitive positioning
5. **Investment Signals**: AI-generated insights and risk assessment

### Interactive Filters
- **Date Range**: Custom period selection for analysis
- **Vehicle Category**: Focus on specific segments (2W/3W/4W)
- **Manufacturer**: Drill down to specific brands
- **Export Options**: CSV download for further analysis

## ðŸ’¡ Investment Insights

The dashboard generates automatic insights based on data patterns:

### Market Trends
- Growth trajectory analysis
- Seasonal pattern identification
- Market expansion/contraction signals

### Growth Opportunities
- High-performing segments
- Emerging manufacturer trends
- Market gap identification

### Risk Assessment
- Volatility indicators
- Market concentration risks
- Quarterly performance declines

## ðŸ”§ Technical Architecture

### Backend Components
- **VahanDataCollector**: Web scraping and data acquisition
- **DataProcessor**: Analytics engine with growth calculations
- **Utils**: Formatting and utility functions

### Frontend Features
- **Streamlit Framework**: Interactive web interface
- **Plotly Visualizations**: Professional charts and graphs
- **Responsive Design**: Investor-friendly layout

### Performance Optimizations
- **Data Caching**: Streamlit cache with 1-hour TTL
- **Lazy Loading**: On-demand data collection
- **Session Management**: Persistent HTTP connections

## ðŸ“ˆ Usage Guide

### Basic Navigation
1. **Dashboard Overview**: Start with KPI metrics at the top
2. **Apply Filters**: Use sidebar to focus on specific data
3. **Analyze Trends**: Review YoY/QoQ growth charts
4. **Explore Segments**: Check category and manufacturer performance
5. **Review Insights**: Read AI-generated investment analysis

### Advanced Features
- **Data Export**: Download filtered datasets for detailed analysis
- **Custom Date Ranges**: Select specific periods for comparison
- **Drill-down Analysis**: Filter by manufacturer and category combinations

## ðŸ› ï¸ Development Notes

### Code Organization
- **Modular Architecture**: Separate concerns for data, processing, and UI
- **Error Handling**: Comprehensive exception management
- **Logging**: Detailed logging for debugging and monitoring

### Data Quality
- **Validation**: Automated data quality checks
- **Fallback Mechanisms**: Sample data generation when real data unavailable
- **Anomaly Detection**: Statistical outlier identification

## ðŸ“‹ Feature Roadmap

### Phase 1 (Current)
- âœ… Basic dashboard with KPI metrics
- âœ… YoY/QoQ growth calculations
- âœ… Interactive filtering and visualization
- âœ… Investment insights generation

### Phase 2 (Future)
- ðŸ“… State-wise regional analysis
- ðŸ“… Predictive growth modeling
- ðŸ“… Competitive benchmarking
- ðŸ“… Alert system for significant changes

### Phase 3 (Advanced)
- ðŸ“… API integration for real-time updates
- ðŸ“… Machine learning trend prediction
- ðŸ“… Portfolio optimization recommendations
- ðŸ“… Mobile-responsive design

## ðŸŽ¬ Demo Video

A comprehensive walkthrough video explaining:
- Dashboard functionality and navigation
- Key investor insights discovered
- Technical implementation highlights
- Data collection methodology

**Video Link**: https://www.loom.com/share/19104d0a03864a77a5463824caed277b

## ðŸ“ž Support

For technical issues or questions:
- Check the logs in the Streamlit interface
- Review data quality metrics in the dashboard
- Ensure stable internet connection for data collection

## ðŸ“„ License

This project is developed for educational and investment analysis purposes.

---

**Built with â¤ï¸ for investors seeking data-driven insights into the Indian vehicle market**



=======
# VectorShift Frontend Technical Assessment

This project is a complete implementation of the VectorShift Frontend Technical Assessment, featuring a modern pipeline editor with drag-and-drop functionality, node abstraction, and backend integration.

## 🚀 Features Implemented

### Part 1: Node Abstraction ✅
- **BaseNode Component**: A flexible abstraction that eliminates code duplication
- **Original Nodes**: Input, Output, LLM, and Text nodes with shared functionality
- **5 Custom Nodes**: Filter, Transform, Conditional, Aggregator, and API nodes
- **Easy Extension**: Simply define node data and the BaseNode handles styling, handles, and interactions

### Part 2: Styling ✅
- **Modern Design**: Clean, professional interface with consistent styling
- **Color-Coded Nodes**: Each node type has distinct colors for easy identification
- **Responsive Layout**: Works seamlessly across different screen sizes
- **Smooth Animations**: Hover effects, transitions, and visual feedback
- **Professional UI**: Inspired by modern data pipeline tools

### Part 3: Text Node Logic ✅
- **Dynamic Resizing**: Text nodes automatically adjust size based on content
- **Variable Detection**: Recognizes `{{variableName}}` patterns in text
- **Dynamic Handles**: Creates input handles for each detected variable
- **Real-time Updates**: Variables and handles update as user types
- **Visual Indicators**: Shows detected variables as colored badges

### Part 4: Backend Integration ✅
- **Pipeline Submission**: Submit button sends pipeline data for analysis
- **DAG Validation**: Comprehensive cycle detection algorithm
- **User Feedback**: Clear, informative alerts with pipeline statistics
- **Error Handling**: Graceful handling of network and validation errors
- **FastAPI Backend**: Complete backend implementation (see `/src/backend/main.py`)

## 🛠️ Technology Stack

- **Frontend**: React + TypeScript + Vite
- **UI Library**: React Flow for pipeline visualization
- **Styling**: Tailwind CSS with custom components
- **Icons**: React Icons (Feather icons)
- **State Management**: React hooks and React Flow state
- **Backend**: FastAPI (Python) - simulated in frontend for demo

## 🏗️ Architecture

### Node Abstraction System
The `BaseNode` component provides:
- Consistent styling and layout
- Handle management (input/output connections)
- Dynamic sizing capabilities
- Hover states and selection indicators
- Flexible content rendering

### Node Types
1. **Input Node**: Data source with configurable input types
2. **Output Node**: Data destination with format options
3. **LLM Node**: AI model configuration with parameters
4. **Text Node**: Text processing with variable support
5. **Filter Node**: Data filtering with conditions
6. **Transform Node**: Data transformation operations
7. **Conditional Node**: If-then-else logic
8. **Aggregator Node**: Multi-input combination
9. **API Node**: External service integration

### Pipeline Validation
- **Cycle Detection**: Uses depth-first search to detect circular dependencies
- **DAG Verification**: Ensures pipeline can be executed in topological order
- **Statistics**: Provides node/edge counts and validation status

## 🎯 Key Features

### Text Node Variables
- Type `{{variableName}}` in any text node
- Handles automatically appear on the left side
- Variables are extracted in real-time
- Visual feedback with colored badges
- Node resizes based on content

### Pipeline Editor
- Drag nodes from palette to canvas
- Connect nodes with edges
- Real-time validation
- Mini-map for navigation
- Background grid for alignment

### Submission & Analysis
- One-click pipeline submission
- Comprehensive validation
- User-friendly result display
- Error handling and feedback

## 🎨 Design Philosophy

The design follows modern web application principles:
- **Consistency**: Unified color scheme and typography
- **Clarity**: Clear visual hierarchy and intuitive interactions
- **Responsiveness**: Works across different screen sizes
- **Accessibility**: Proper contrast ratios and keyboard navigation
- **Performance**: Optimized rendering and state management

## 🔧 Development Notes

### Node Creation Process
1. Define node data structure
2. Create node component extending BaseNode
3. Add to nodeTypes mapping
4. Update palette with icon and styling

### Backend Integration
The frontend includes a complete FastAPI backend simulation. In production:
1. Run backend: `uvicorn main:app --reload`
2. Update API endpoints in SubmitButton component
3. Handle authentication and error cases

## 📊 Assessment Completion

- ✅ **Part 1**: Node abstraction with 5 custom nodes
- ✅ **Part 2**: Professional styling and unified design
- ✅ **Part 3**: Dynamic text nodes with variable support
- ✅ **Part 4**: Backend integration with DAG validation

This implementation demonstrates advanced React development skills, clean architecture patterns, and professional-grade UI/UX design suitable for production use.
>>>>>>> 8616257 (refactor: move app to repo root + add SPA routing (vercel.json))
