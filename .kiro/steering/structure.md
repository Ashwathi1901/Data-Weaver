# Project Structure

## Organization Principles
- Separate backend data processing from frontend visualization
- Keep data services modular and testable
- Clear separation between data fetching, processing, and presentation
- Maintain consistent naming for dataset combinations

## Folder Structure
```
data-mashup-dashboard/
├── backend/
│   ├── services/
│   │   ├── weather_service.py      # Weather API integration
│   │   ├── trends_service.py       # Google Trends integration
│   │   ├── stock_service.py        # Stock market data
│   │   └── moon_service.py         # Moon phase data
│   ├── analysis/
│   │   ├── correlation_service.py  # Statistical analysis
│   │   └── formatter.py           # Data formatting
│   ├── app.py                     # Main Flask application
│   ├── config.py                  # Configuration and API keys
│   └── requirements.txt           # Python dependencies
├── frontend/
│   ├── index.html                 # Main dashboard
│   ├── css/
│   │   └── styles.css            # Styling
│   ├── js/
│   │   ├── script.js             # Main functionality
│   │   ├── charts.js             # Chart rendering
│   │   └── mashup-selector.js    # Dataset combination logic
│   └── assets/                   # Images, icons
├── tests/
│   ├── test_correlations.py      # Test correlation calculations
│   └── test_api_services.py      # Test API integrations
└── .kiro/
    └── steering/                 # AI assistant guidance
```

## File Naming Conventions
- **Services**: `{dataset}_service.py` (e.g., weather_service.py)
- **API Endpoints**: `/api/{dataset}` (e.g., /api/weather)
- **Mashup Combinations**: `{dataset1}_vs_{dataset2}` format
- **Chart IDs**: `{dataset}-chart` (e.g., weather-chart, correlation-chart)

## Code Organization

### Backend Structure
- **Services Layer**: Each data source has its own service module
- **Analysis Layer**: Correlation and statistical processing
- **API Layer**: RESTful endpoints for frontend consumption
- **Configuration**: Centralized config for API keys and settings

### Frontend Structure
- **Modular JavaScript**: Separate files for charts, API calls, UI logic
- **Component-based**: Reusable chart components for different datasets
- **Responsive Design**: Mobile-first CSS approach

## Data Flow Architecture
1. **Fetch**: Services retrieve data from external APIs
2. **Process**: Analysis modules compute correlations and insights
3. **Format**: Formatter prepares JSON for frontend consumption
4. **Visualize**: Frontend renders interactive charts and insights
5. **Interact**: Users can explore different dataset combinations

## Configuration Management
- **API Keys**: Store in environment variables or config.py
- **Dataset Mappings**: Central configuration for available combinations
- **Chart Settings**: Consistent styling and interaction patterns
- **Error Messages**: User-friendly error handling and fallbacks