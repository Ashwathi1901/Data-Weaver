from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import requests
import json
from datetime import datetime, timedelta
import time
from pytrends.request import TrendReq
import numpy as np
from scipy.stats import pearsonr
import os
from config import config

# Initialize Flask app
app = Flask(__name__)

# Load configuration
config_name = os.environ.get('FLASK_CONFIG', 'default')
app.config.from_object(config[config_name])

# Initialize CORS
CORS(app, origins=app.config['CORS_ORIGINS'])

# Configuration shortcuts
WEATHER_API_KEY = app.config['OPENWEATHER_API_KEY']
WEATHER_BASE_URL = app.config['OPENWEATHER_BASE_URL']
MOON_API_URL = app.config['USNO_MOON_API_URL']

class WeatherService:
    def __init__(self, api_key):
        self.api_key = api_key
        
    def get_weather_data(self, city="London", days=30):
        """Get weather data for the past month"""
        try:
            # Current weather
            current_url = f"{WEATHER_BASE_URL}/weather"
            params = {
                'q': city,
                'appid': self.api_key,
                'units': 'metric'
            }
            
            response = requests.get(current_url, params=params, timeout=10)
            if response.status_code != 200:
                return self._get_mock_weather_data()
                
            current_data = response.json()
            
            # Generate historical-like data (mock for demo)
            weather_data = []
            base_temp = current_data['main']['temp']
            
            for i in range(days):
                date = datetime.now() - timedelta(days=days-i)
                temp_variation = np.random.normal(0, 5)
                weather_data.append({
                    'date': date.strftime('%Y-%m-%d'),
                    'temperature': round(base_temp + temp_variation, 1),
                    'humidity': current_data['main']['humidity'] + np.random.randint(-20, 20),
                    'description': current_data['weather'][0]['description']
                })
                
            return weather_data
            
        except Exception as e:
            print(f"Weather API error: {e}")
            return self._get_mock_weather_data()
    
    def _get_mock_weather_data(self):
        """Fallback mock data"""
        weather_data = []
        for i in range(30):
            date = datetime.now() - timedelta(days=30-i)
            weather_data.append({
                'date': date.strftime('%Y-%m-%d'),
                'temperature': round(15 + np.random.normal(0, 8), 1),
                'humidity': 60 + np.random.randint(-30, 30),
                'description': 'partly cloudy'
            })
        return weather_data

class TrendsService:
    def __init__(self):
        self.pytrends = TrendReq(hl='en-US', tz=360)
        
    def get_food_trends(self, keywords=['pizza delivery', 'food delivery'], days=30):
        """Get Google Trends data for food ordering"""
        try:
            # Set timeframe for last 30 days
            timeframe = f'{datetime.now() - timedelta(days=days):%Y-%m-%d} {datetime.now():%Y-%m-%d}'
            
            self.pytrends.build_payload(keywords, cat=0, timeframe=timeframe, geo='', gprop='')
            trends_data = self.pytrends.interest_over_time()
            
            if trends_data.empty:
                return self._get_mock_trends_data()
            
            # Convert to our format
            result = []
            for date, row in trends_data.iterrows():
                result.append({
                    'date': date.strftime('%Y-%m-%d'),
                    'interest': int(row[keywords[0]]) if keywords[0] in row else int(row.iloc[0]),
                    'keyword': keywords[0]
                })
                
            return result
            
        except Exception as e:
            print(f"Trends API error: {e}")
            return self._get_mock_trends_data()
    
    def _get_mock_trends_data(self):
        """Fallback mock data"""
        trends_data = []
        for i in range(30):
            date = datetime.now() - timedelta(days=30-i)
            # Simulate higher food delivery interest on weekends and bad weather days
            base_interest = 50
            if date.weekday() >= 5:  # Weekend
                base_interest += 20
            trends_data.append({
                'date': date.strftime('%Y-%m-%d'),
                'interest': base_interest + np.random.randint(-15, 25),
                'keyword': 'food delivery'
            })
        return trends_data

class MoonService:
    def get_moon_phases(self, days=30):
        """Get moon phase data"""
        try:
            # For demo, we'll generate mock moon phase data
            # The actual USNO API requires specific date formatting
            return self._get_mock_moon_data()
            
        except Exception as e:
            print(f"Moon API error: {e}")
            return self._get_mock_moon_data()
    
    def _get_mock_moon_data(self):
        """Generate mock moon phase data"""
        phases = ['New Moon', 'Waxing Crescent', 'First Quarter', 'Waxing Gibbous', 
                 'Full Moon', 'Waning Gibbous', 'Last Quarter', 'Waning Crescent']
        
        moon_data = []
        for i in range(30):
            date = datetime.now() - timedelta(days=30-i)
            # Approximate 29.5 day lunar cycle
            phase_index = int((i / 29.5) * 8) % 8
            illumination = abs(np.sin((i / 29.5) * 2 * np.pi)) * 100
            
            moon_data.append({
                'date': date.strftime('%Y-%m-%d'),
                'phase': phases[phase_index],
                'illumination': round(illumination, 1)
            })
            
        return moon_data

class CorrelationService:
    @staticmethod
    def calculate_correlation(data1, data2, key1, key2):
        """Calculate Pearson correlation between two datasets"""
        try:
            # Align dates and extract values
            dates1 = {item['date']: item[key1] for item in data1}
            dates2 = {item['date']: item[key2] for item in data2}
            
            common_dates = set(dates1.keys()) & set(dates2.keys())
            if len(common_dates) < 3:
                return 0, "Insufficient data"
            
            values1 = [dates1[date] for date in sorted(common_dates)]
            values2 = [dates2[date] for date in sorted(common_dates)]
            
            correlation, p_value = pearsonr(values1, values2)
            return correlation, p_value
            
        except Exception as e:
            return 0, f"Error: {e}"

# Initialize services
weather_service = WeatherService(WEATHER_API_KEY)
trends_service = TrendsService()
moon_service = MoonService()
correlation_service = CorrelationService()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/mashup/<mashup_type>')
def get_mashup_data(mashup_type):
    """Get mashup data for different combinations"""
    try:
        if mashup_type == 'weather-food':
            weather_data = weather_service.get_weather_data()
            food_data = trends_service.get_food_trends()
            
            correlation, p_value = correlation_service.calculate_correlation(
                weather_data, food_data, 'temperature', 'interest'
            )
            
            insight = generate_weather_food_insight(correlation, weather_data, food_data)
            
            return jsonify({
                'weather': weather_data,
                'food': food_data,
                'correlation': correlation,
                'p_value': p_value,
                'insight': insight
            })
            
        elif mashup_type == 'moon-food':
            moon_data = moon_service.get_moon_phases()
            food_data = trends_service.get_food_trends()
            
            correlation, p_value = correlation_service.calculate_correlation(
                moon_data, food_data, 'illumination', 'interest'
            )
            
            insight = generate_moon_food_insight(correlation, moon_data, food_data)
            
            return jsonify({
                'moon': moon_data,
                'food': food_data,
                'correlation': correlation,
                'p_value': p_value,
                'insight': insight
            })
            
        elif mashup_type == 'weather-moon':
            weather_data = weather_service.get_weather_data()
            moon_data = moon_service.get_moon_phases()
            
            correlation, p_value = correlation_service.calculate_correlation(
                weather_data, moon_data, 'temperature', 'illumination'
            )
            
            insight = generate_weather_moon_insight(correlation, weather_data, moon_data)
            
            return jsonify({
                'weather': weather_data,
                'moon': moon_data,
                'correlation': correlation,
                'p_value': p_value,
                'insight': insight
            })
            
        else:
            return jsonify({'error': 'Invalid mashup type'}), 400
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def generate_weather_food_insight(correlation, weather_data, food_data):
    """Generate creative insights for weather vs food delivery correlation"""
    
    # Extract data for analysis
    temps = [d['temperature'] for d in weather_data]
    interests = [d['interest'] for d in food_data[:len(temps)]]
    dates = [d['date'] for d in weather_data]
    
    # Find interesting patterns
    max_temp_day = max(weather_data, key=lambda x: x['temperature'])
    min_temp_day = min(weather_data, key=lambda x: x['temperature'])
    
    # Find corresponding food interest for extreme weather days
    max_temp_food = next((f['interest'] for f in food_data if f['date'] == max_temp_day['date']), 50)
    min_temp_food = next((f['interest'] for f in food_data if f['date'] == min_temp_day['date']), 50)
    
    # Weekend vs weekday analysis
    weekend_temps = []
    weekend_food = []
    weekday_temps = []
    weekday_food = []
    
    for i, date_str in enumerate(dates):
        date_obj = datetime.strptime(date_str, '%Y-%m-%d')
        if date_obj.weekday() >= 5:  # Weekend
            weekend_temps.append(temps[i])
            if i < len(interests):
                weekend_food.append(interests[i])
        else:  # Weekday
            weekday_temps.append(temps[i])
            if i < len(interests):
                weekday_food.append(interests[i])
    
    avg_weekend_food = np.mean(weekend_food) if weekend_food else 50
    avg_weekday_food = np.mean(weekday_food) if weekday_food else 50
    
    # Temperature comfort zone analysis
    comfort_zone = [t for t in temps if 18 <= t <= 25]  # Comfortable temperature range
    cold_days = [t for t in temps if t < 10]
    hot_days = [t for t in temps if t > 30]
    
    # Generate creative insights
    insights = []
    
    # Extreme weather insight
    if max_temp_day['temperature'] - min_temp_day['temperature'] > 15:
        temp_diff = max_temp_day['temperature'] - min_temp_day['temperature']
        food_diff = max_temp_food - min_temp_food
        insights.append(f"🌡️ Temperature swings of {temp_diff:.1f}°C created a {abs(food_diff):.0f}-point shift in food delivery interest!")
    
    # Weekend behavior insight
    weekend_boost = avg_weekend_food - avg_weekday_food
    if abs(weekend_boost) > 10:
        weekend_behavior = "surge" if weekend_boost > 0 else "drop"
        insights.append(f"🎉 Weekends show a {abs(weekend_boost):.0f}-point {weekend_behavior} in food delivery searches compared to weekdays!")
    
    # Weather comfort zone insight
    if len(comfort_zone) > 5:
        comfort_avg_food = np.mean([interests[i] for i, t in enumerate(temps) if 18 <= t <= 25 and i < len(interests)])
        insights.append(f"🏠 During comfortable weather (18-25°C), people maintain steady food ordering habits at {comfort_avg_food:.0f}/100 interest.")
    
    # Extreme weather patterns
    if len(cold_days) > 3:
        cold_food_avg = np.mean([interests[i] for i, t in enumerate(temps) if t < 10 and i < len(interests)])
        insights.append(f"🥶 On freezing days (<10°C), food delivery interest spikes to {cold_food_avg:.0f}/100 - nobody wants to cook when it's cold!")
    
    if len(hot_days) > 3:
        hot_food_avg = np.mean([interests[i] for i, t in enumerate(temps) if t > 30 and i < len(interests)])
        insights.append(f"🔥 During heatwaves (>30°C), food delivery interest hits {hot_food_avg:.0f}/100 - too hot to cook!")
    
    # Correlation insight with context
    if abs(correlation) > 0.4:
        direction = "increases" if correlation > 0 else "decreases"
        insights.append(f"📈 Statistical correlation of {correlation:.2f} reveals that as temperature {direction}, food delivery interest follows suit.")
    else:
        insights.append(f"🎲 Weather seems unpredictable for food ordering (correlation: {correlation:.2f}) - human cravings are wonderfully chaotic!")
    
    # Seasonal behavior prediction
    avg_temp = np.mean(temps)
    if avg_temp < 15:
        insights.append(f"❄️ This appears to be winter data (avg {avg_temp:.1f}°C) - expect more comfort food orders and hot soup deliveries!")
    elif avg_temp > 25:
        insights.append(f"☀️ Summer vibes detected (avg {avg_temp:.1f}°C) - ice cream and cold drink deliveries likely dominating!")
    
    return " ".join(insights[:3])  # Return top 3 most interesting insights

def generate_moon_food_insight(correlation, moon_data, food_data):
    """Generate creative insights for moon phase vs food delivery correlation"""
    
    # Extract data for analysis
    illuminations = [d['illumination'] for d in moon_data]
    interests = [d['interest'] for d in food_data[:len(illuminations)]]
    phases = [d['phase'] for d in moon_data]
    
    # Analyze by moon phases
    phase_analysis = {}
    for i, phase in enumerate(phases):
        if phase not in phase_analysis:
            phase_analysis[phase] = []
        if i < len(interests):
            phase_analysis[phase].append(interests[i])
    
    # Calculate averages for each phase
    phase_averages = {phase: np.mean(values) for phase, values in phase_analysis.items() if values}
    
    # Find most and least active phases
    if phase_averages:
        most_active_phase = max(phase_averages, key=phase_averages.get)
        least_active_phase = min(phase_averages, key=phase_averages.get)
        most_active_score = phase_averages[most_active_phase]
        least_active_score = phase_averages[least_active_phase]
    else:
        most_active_phase = "Full Moon"
        least_active_phase = "New Moon"
        most_active_score = 60
        least_active_score = 40
    
    # Full moon vs New moon analysis
    full_moon_food = [interests[i] for i, illum in enumerate(illuminations) if illum > 90 and i < len(interests)]
    new_moon_food = [interests[i] for i, illum in enumerate(illuminations) if illum < 10 and i < len(interests)]
    
    full_moon_avg = np.mean(full_moon_food) if full_moon_food else 50
    new_moon_avg = np.mean(new_moon_food) if new_moon_food else 50
    
    # Waxing vs Waning analysis
    waxing_phases = ['Waxing Crescent', 'First Quarter', 'Waxing Gibbous']
    waning_phases = ['Waning Gibbous', 'Last Quarter', 'Waning Crescent']
    
    waxing_food = [interests[i] for i, phase in enumerate(phases) if phase in waxing_phases and i < len(interests)]
    waning_food = [interests[i] for i, phase in enumerate(phases) if phase in waning_phases and i < len(interests)]
    
    waxing_avg = np.mean(waxing_food) if waxing_food else 50
    waning_avg = np.mean(waning_food) if waning_food else 50
    
    # Generate creative insights
    insights = []
    
    # Phase-specific behavior
    phase_diff = most_active_score - least_active_score
    if phase_diff > 15:
        insights.append(f"🌙 {most_active_phase} triggers peak food cravings ({most_active_score:.0f}/100) while {least_active_phase} sees the lowest appetite ({least_active_score:.0f}/100)!")
    
    # Full moon effect
    full_new_diff = full_moon_avg - new_moon_avg
    if abs(full_new_diff) > 10:
        if full_new_diff > 0:
            insights.append(f"🌕 Full moon madness! Food delivery spikes {full_new_diff:.0f} points higher than during new moons - lunar hunger is real!")
        else:
            insights.append(f"🌑 New moon mystery: People order {abs(full_new_diff):.0f} points more food in darkness than under full moonlight!")
    
    # Waxing vs Waning behavior
    wax_wan_diff = waxing_avg - waning_avg
    if abs(wax_wan_diff) > 8:
        if wax_wan_diff > 0:
            insights.append(f"📈 As the moon grows brighter, so does appetite! Waxing phases see {wax_wan_diff:.0f} more food delivery interest than waning phases.")
        else:
            insights.append(f"📉 Fading moonlight, growing hunger! Waning phases boost food orders by {abs(wax_wan_diff):.0f} points over waxing phases.")
    
    # Illumination patterns
    high_illum_food = [interests[i] for i, illum in enumerate(illuminations) if illum > 75 and i < len(interests)]
    low_illum_food = [interests[i] for i, illum in enumerate(illuminations) if illum < 25 and i < len(interests)]
    
    if high_illum_food and low_illum_food:
        bright_avg = np.mean(high_illum_food)
        dark_avg = np.mean(low_illum_food)
        illum_diff = bright_avg - dark_avg
        
        if abs(illum_diff) > 5:
            mood = "bright" if illum_diff > 0 else "dark"
            insights.append(f"💡 Humans are more food-motivated during {mood} lunar periods - {abs(illum_diff):.0f} point difference in ordering behavior!")
    
    # Correlation insight with mystical twist
    if abs(correlation) > 0.3:
        direction = "waxes" if correlation > 0 else "wanes"
        insights.append(f"🔮 Ancient wisdom confirmed! As lunar energy {direction}, so does our collective food desire (correlation: {correlation:.2f}).")
    else:
        insights.append(f"🎭 The moon keeps its secrets! Food cravings dance to their own rhythm, independent of lunar cycles (correlation: {correlation:.2f}).")
    
    # Werewolf joke insight
    if any("Full Moon" in phase for phase in phases):
        insights.append(f"🐺 No werewolf transformations detected, but food delivery apps definitely see some beast-like appetites during full moons!")
    
    return " ".join(insights[:3])  # Return top 3 most interesting insights

def generate_weather_moon_insight(correlation, weather_data, moon_data):
    """Generate creative insights for weather vs moon phase correlation"""
    
    # Extract data for analysis
    temps = [d['temperature'] for d in weather_data]
    illuminations = [d['illumination'] for d in moon_data[:len(temps)]]
    phases = [d['phase'] for d in moon_data[:len(temps)]]
    
    # Find temperature extremes and corresponding moon phases
    max_temp_day = max(weather_data, key=lambda x: x['temperature'])
    min_temp_day = min(weather_data, key=lambda x: x['temperature'])
    
    max_temp_moon = next((m['phase'] for m in moon_data if m['date'] == max_temp_day['date']), 'Unknown')
    min_temp_moon = next((m['phase'] for m in moon_data if m['date'] == min_temp_day['date']), 'Unknown')
    
    # Analyze temperature patterns during different moon phases
    phase_temps = {}
    for i, phase in enumerate(phases):
        if phase not in phase_temps:
            phase_temps[phase] = []
        if i < len(temps):
            phase_temps[phase].append(temps[i])
    
    phase_temp_averages = {phase: np.mean(temp_list) for phase, temp_list in phase_temps.items() if temp_list}
    
    # Find warmest and coolest moon phases
    if phase_temp_averages:
        warmest_phase = max(phase_temp_averages, key=phase_temp_averages.get)
        coolest_phase = min(phase_temp_averages, key=phase_temp_averages.get)
        warmest_temp = phase_temp_averages[warmest_phase]
        coolest_temp = phase_temp_averages[coolest_phase]
    else:
        warmest_phase = "Full Moon"
        coolest_phase = "New Moon"
        warmest_temp = 20
        coolest_temp = 15
    
    # Analyze illumination vs temperature patterns
    bright_temps = [temps[i] for i, illum in enumerate(illuminations) if illum > 75 and i < len(temps)]
    dark_temps = [temps[i] for i, illum in enumerate(illuminations) if illum < 25 and i < len(temps)]
    
    bright_avg = np.mean(bright_temps) if bright_temps else np.mean(temps)
    dark_avg = np.mean(dark_temps) if dark_temps else np.mean(temps)
    
    # Generate creative insights
    insights = []
    
    # Extreme weather and moon phase coincidence
    if max_temp_day['temperature'] - min_temp_day['temperature'] > 15:
        temp_range = max_temp_day['temperature'] - min_temp_day['temperature']
        insights.append(f"🌡️ Cosmic coincidence! The hottest day ({max_temp_day['temperature']:.1f}°C) occurred during {max_temp_moon}, while the coldest ({min_temp_day['temperature']:.1f}°C) happened during {min_temp_moon}!")
    
    # Moon phase temperature patterns
    phase_temp_diff = warmest_temp - coolest_temp
    if phase_temp_diff > 5:
        insights.append(f"🌙 {warmest_phase} brings the heat at {warmest_temp:.1f}°C average, while {coolest_phase} keeps things cool at {coolest_temp:.1f}°C - a {phase_temp_diff:.1f}°C lunar temperature swing!")
    
    # Brightness vs temperature correlation
    bright_dark_diff = bright_avg - dark_avg
    if abs(bright_dark_diff) > 3:
        if bright_dark_diff > 0:
            insights.append(f"☀️ Brighter moons coincide with warmer weather! Bright lunar periods average {bright_dark_diff:.1f}°C warmer than dark phases.")
        else:
            insights.append(f"❄️ Dark moon mystery: Dim lunar periods are actually {abs(bright_dark_diff):.1f}°C warmer than bright moonlit nights!")
    
    # Seasonal moon behavior
    avg_temp = np.mean(temps)
    if avg_temp < 10:
        insights.append(f"🌨️ Winter moon magic! Even during cold months (avg {avg_temp:.1f}°C), lunar cycles continue their celestial dance - moon phases don't hibernate!")
    elif avg_temp > 25:
        insights.append(f"🌞 Summer lunar symphony! Hot weather (avg {avg_temp:.1f}°C) pairs with moon phases in nature's perfect temperature-lunar ballet!")
    
    # Correlation insight with mystical interpretation
    if abs(correlation) > 0.3:
        direction = "rises" if correlation > 0 else "falls"
        insights.append(f"🔮 Ancient astronomers would be amazed! As lunar illumination increases, temperature {direction} in harmony (correlation: {correlation:.2f}).")
    else:
        insights.append(f"🌌 Weather and moon dance to different rhythms! Temperature patterns remain independent of lunar cycles (correlation: {correlation:.2f}) - Earth's atmosphere has its own beat!")
    
    # Full moon temperature analysis
    full_moon_temps = [temps[i] for i, phase in enumerate(phases) if 'Full Moon' in phase and i < len(temps)]
    if full_moon_temps:
        full_moon_avg = np.mean(full_moon_temps)
        overall_avg = np.mean(temps)
        full_moon_diff = full_moon_avg - overall_avg
        
        if abs(full_moon_diff) > 2:
            warmer_cooler = "warmer" if full_moon_diff > 0 else "cooler"
            insights.append(f"🌕 Full moon thermal effect! Full moons are {abs(full_moon_diff):.1f}°C {warmer_cooler} than average - lunar heating or cooling at work?")
    
    return " ".join(insights[:3])  # Return top 3 most interesting insights

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)