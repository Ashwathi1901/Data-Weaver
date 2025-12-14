"""
Configuration file for Data Mashup Dashboard
"""
import os
from datetime import timedelta

class Config:
    # Flask Configuration
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DEBUG = os.environ.get('FLASK_DEBUG', 'True').lower() == 'true'
    
    # API Keys - Set these as environment variables in production
    OPENWEATHER_API_KEY = os.environ.get('OPENWEATHER_API_KEY') or 'your_openweather_api_key_here'
    
    # API URLs
    OPENWEATHER_BASE_URL = "http://api.openweathermap.org/data/2.5"
    USNO_MOON_API_URL = "https://api.usno.navy.mil/moon"
    
    # Cache Configuration
    CACHE_TIMEOUT = timedelta(minutes=30)  # Cache API responses for 30 minutes
    
    # Rate Limiting
    API_RATE_LIMIT_DELAY = 1  # Seconds between API calls
    
    # Data Processing
    DEFAULT_DAYS = 30  # Default number of days for historical data
    MIN_CORRELATION_SIGNIFICANCE = 0.05  # P-value threshold for significance
    
    # CORS Settings
    CORS_ORIGINS = ["http://localhost:8000", "http://127.0.0.1:8000"]

# Development Configuration
class DevelopmentConfig(Config):
    DEBUG = True
    
# Production Configuration  
class ProductionConfig(Config):
    DEBUG = False
    SECRET_KEY = os.environ.get('SECRET_KEY')
    
    def __init__(self):
        # Production API keys must be set
        if not os.environ.get('OPENWEATHER_API_KEY'):
            raise ValueError("OPENWEATHER_API_KEY environment variable must be set in production")

# Configuration mapping
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}