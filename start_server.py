#!/usr/bin/env python3
"""
Simple server startup script for Data Mashup Dashboard
"""

import os
import sys

# Set environment to development to avoid production config issues
os.environ['FLASK_CONFIG'] = 'development'
os.environ['OPENWEATHER_API_KEY'] = 'demo_key_fallback_data_will_be_used'

# Import and run the Flask app
try:
    from app import app
    print("🌟 Starting Data Mashup Dashboard...")
    print("🌐 Server: http://localhost:8000")
    print("📊 Features: Weather vs Food Delivery, Moon vs Food Trends")
    print("💡 Using fallback data (set OPENWEATHER_API_KEY for live data)")
    print("=" * 60)
    
    app.run(host='0.0.0.0', port=8000, debug=True)
    
except Exception as e:
    print(f"❌ Error starting server: {e}")
    sys.exit(1)