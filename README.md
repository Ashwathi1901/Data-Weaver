# 🌟 Data Mashup Dashboard

A beautiful glassmorphism dashboard that combines unrelated datasets to reveal hidden correlations and insights.

## ✨ Features

- **Interactive Glassmorphism UI** - Modern, clean design with glass-like effects
- **Multiple Data Mashups** - Weather vs Food Delivery, Moon Phases vs Food Trends
- **Real-time Correlations** - Statistical analysis with Pearson correlation
- **AI-Generated Insights** - Meaningful explanations of data relationships
- **Responsive Design** - Works on desktop, tablet, and mobile devices

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- OpenWeatherMap API key (free at https://openweathermap.org/api)

### Installation

1. **Clone and setup**
```bash
git clone <repository-url>
cd data-mashup-dashboard
pip install -r requirements.txt
```

2. **Configure API Keys**
```bash
# Option 1: Environment variables (recommended)
export OPENWEATHER_API_KEY="your_api_key_here"

# Option 2: Edit config.py directly (for development)
# Replace 'your_openweather_api_key_here' in config.py
```

3. **Run the dashboard**
```bash
python app.py
```

4. **Open your browser**
Navigate to `http://localhost:8000`

## 🎯 Available Data Mashups

### 🌤️ Weather vs 🍕 Food Delivery
Explores the correlation between temperature and food delivery search trends. Discover if people order more food when it's cold or hot!

### 🌙 Moon Phases vs 🍕 Food Delivery  
Investigates whether lunar cycles influence human food ordering behavior. Are we more likely to order pizza during a full moon?

## 🛠️ Technology Stack

- **Backend**: Python, Flask, NumPy, SciPy
- **Frontend**: HTML5, CSS3, JavaScript, Chart.js
- **APIs**: OpenWeatherMap, Google Trends (PyTrends), US Naval Observatory
- **Styling**: Glassmorphism CSS with backdrop filters

## 📊 Data Sources

- **Weather Data**: OpenWeatherMap API for temperature, humidity, conditions
- **Food Trends**: Google Trends via PyTrends for food delivery search interest
- **Moon Phases**: US Naval Observatory API for lunar cycle data

## 🔧 Configuration

### Environment Variables
```bash
OPENWEATHER_API_KEY=your_openweather_api_key
FLASK_DEBUG=True  # Set to False in production
SECRET_KEY=your_secret_key_for_production
```

### API Rate Limits
- OpenWeatherMap: 1000 calls/day (free tier)
- Google Trends: Built-in rate limiting via PyTrends
- USNO Moon API: No explicit limits

## 🎨 UI Features

- **Glassmorphism Design** - Translucent cards with backdrop blur effects
- **Interactive Charts** - Hover effects and responsive visualizations  
- **Correlation Display** - Visual correlation strength indicators
- **Loading States** - Smooth loading animations
- **Error Handling** - User-friendly error messages with fallback data

## 📱 Responsive Design

The dashboard adapts to different screen sizes:
- **Desktop**: Full grid layout with side-by-side charts
- **Tablet**: Stacked layout with optimized chart sizes
- **Mobile**: Single column with touch-friendly controls

## 🔍 How It Works

1. **Data Fetching**: Services retrieve data from external APIs
2. **Processing**: Statistical analysis calculates correlations
3. **Visualization**: Interactive charts display individual and combined data
4. **Insights**: AI-generated explanations help interpret the results

## 🚀 Deployment

### Local Development
```bash
python app.py  # Runs on http://localhost:8000
```

### Production Deployment
1. Set environment variables for API keys
2. Use a production WSGI server like Gunicorn:
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

MIT License - feel free to use this project for learning and experimentation!

## 🎯 Future Enhancements

- Additional data source combinations
- User-selectable date ranges
- Export functionality for charts and insights
- Real-time data streaming
- Machine learning predictions