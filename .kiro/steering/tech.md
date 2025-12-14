# Technology Stack

## Backend
- **Python**: Core backend language
- **Flask/FastAPI**: Web framework for API endpoints
- **Requests**: HTTP client for external API calls
- **Pandas**: Data manipulation and analysis
- **NumPy**: Statistical calculations (correlations)
- **JSON**: Data formatting and API responses

## Frontend
- **HTML/CSS/JavaScript**: Core web technologies
- **Chart.js or D3.js**: Interactive data visualizations
- **Fetch API**: Frontend-backend communication
- **Responsive CSS**: Clean, mobile-friendly design

## Data Sources & APIs
- **Weather API**: OpenWeatherMap or similar for weather data
- **Google Trends API**: Proxy for food ordering/consumer behavior
- **Stock APIs**: Alpha Vantage, Yahoo Finance for market data
- **Moon Phase API**: Astronomical data for lunar cycles

## Common Commands

```bash
# Development
python app.py                    # Start development server
python -m flask run             # Alternative Flask startup

# Dependencies
pip install -r requirements.txt # Install Python packages
pip freeze > requirements.txt   # Update dependencies

# Testing
python -m pytest               # Run tests
python test_correlations.py    # Test correlation logic

# Data Processing
python fetch_data.py           # Manual data fetch for testing
python correlation_test.py     # Test correlation calculations
```

## Environment Setup
- **API Keys**: Weather API, Google Trends, Stock API keys
- **CORS**: Configure for frontend-backend communication
- **Rate Limiting**: Handle API rate limits gracefully
- **Error Handling**: Robust error handling for API failures

## File Structure
```
backend/
├── weather_service.py     # Weather API integration
├── trends_service.py      # Google Trends integration  
├── correlation_service.py # Statistical analysis
├── formatter.py          # Data formatting
└── app.py                # Main Flask application

frontend/
├── index.html            # Main dashboard
├── styles.css           # Styling
├── script.js            # Interactive functionality
└── charts.js            # Visualization logic
```