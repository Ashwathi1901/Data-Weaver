@echo off
echo 🌟 Starting Data Mashup Dashboard...
echo 🌐 Server: http://localhost:8000
echo 📊 Features: Weather vs Food Delivery, Moon vs Food Trends
echo 💡 Using fallback data (set OPENWEATHER_API_KEY for live data)
echo ============================================================

set FLASK_CONFIG=development
set OPENWEATHER_API_KEY=demo_key_fallback_data_will_be_used

python start_server.py