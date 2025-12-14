#!/usr/bin/env python3
"""
Data Mashup Dashboard - Startup Script
Runs the Flask application on port 8000
"""

import os
import sys
from app import app

def main():
    """Main entry point for the application"""
    
    # Set default environment if not specified
    if not os.environ.get('FLASK_CONFIG'):
        os.environ['FLASK_CONFIG'] = 'development'
    
    # Check for required API key in production
    if os.environ.get('FLASK_CONFIG') == 'production':
        if not os.environ.get('OPENWEATHER_API_KEY'):
            print("❌ Error: OPENWEATHER_API_KEY environment variable is required in production")
            print("Get your free API key at: https://openweathermap.org/api")
            sys.exit(1)
    
    # Display startup information
    print("🌟 Starting Data Mashup Dashboard...")
    print(f"📊 Environment: {os.environ.get('FLASK_CONFIG', 'development')}")
    print(f"🌐 Server: http://localhost:8000")
    print(f"🔑 API Key: {'✅ Set' if os.environ.get('OPENWEATHER_API_KEY') else '⚠️  Using fallback data'}")
    print("\n🚀 Dashboard Features:")
    print("   • Weather vs Food Delivery correlation")
    print("   • Moon Phases vs Food Trends analysis")
    print("   • Interactive glassmorphism UI")
    print("   • Real-time statistical insights")
    print("\n💡 Tip: Set OPENWEATHER_API_KEY environment variable for live weather data")
    print("=" * 60)
    
    # Run the Flask application
    try:
        app.run(
            host='0.0.0.0',
            port=8000,
            debug=app.config.get('DEBUG', True)
        )
    except KeyboardInterrupt:
        print("\n👋 Dashboard stopped by user")
    except Exception as e:
        print(f"\n❌ Error starting dashboard: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()