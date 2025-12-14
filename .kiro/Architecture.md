
This dashboard combines two unrelated datasets to reveal hidden insights like  Weather vs. Zomato Orders or Stock Prices vs. Moon Phases. 


Data Sources
- Weather API: provides temperature, rainfall, and humidity
- Google Trends: proxy for food ordering intent

Data Flow
1. Fetch data from Weather API and Google Trends
2. Clean and aggregate data in backend
3. Compute correlations (e.g., Pearson correlation)
4. Format summary JSON for QIRO
5. QIRO generates insights and explanatory text
6. Dashboard displays:
   - Graphs for each dataset
   - Combined correlations
   - Text insights

Components
- Backend:
  - weather_service.py
  - trends_service.py
  - correlation_service.py
  - formatter.py
- Frontend:
  - Simple web dashboard with charts and toggle options


## User Interaction
- Dashboard shows default mashup
- Optional toggle: "Try other mashups" to explore different dataset combinations
- AI provides text insights dynamically
