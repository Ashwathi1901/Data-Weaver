# Development Guidelines

## Code Quality Standards
- **Clean Code**: Functions should be small, focused, and well-named
- **Error Handling**: Graceful handling of API failures and data issues
- **Documentation**: Clear docstrings for all functions and classes
- **Type Hints**: Use Python type hints for better code clarity

## API Integration Best Practices
- **Rate Limiting**: Implement proper delays between API calls
- **Caching**: Cache API responses to avoid redundant requests
- **Fallback Data**: Provide sample data when APIs are unavailable
- **Timeout Handling**: Set reasonable timeouts for external API calls

## Data Processing Guidelines
- **Data Validation**: Validate API responses before processing
- **Null Handling**: Handle missing or incomplete data gracefully
- **Normalization**: Ensure datasets are on comparable scales
- **Statistical Significance**: Only highlight meaningful correlations

## Frontend Development
- **Progressive Enhancement**: Ensure basic functionality without JavaScript
- **Loading States**: Show loading indicators during data fetching
- **Error States**: Display user-friendly error messages
- **Accessibility**: Ensure charts and insights are accessible

## Testing Strategy
- **Unit Tests**: Test individual data services and correlation logic
- **Integration Tests**: Test API endpoints and data flow
- **Mock Data**: Use mock responses for reliable testing
- **Edge Cases**: Test with empty data, API failures, invalid responses

## Performance Considerations
- **Lazy Loading**: Load charts only when needed
- **Data Aggregation**: Pre-aggregate data on backend when possible
- **Efficient Rendering**: Use efficient chart libraries and update patterns
- **Memory Management**: Clean up chart instances when switching datasets

## Security Guidelines
- **API Key Protection**: Never expose API keys in frontend code
- **Input Validation**: Validate all user inputs and API parameters
- **CORS Configuration**: Properly configure cross-origin requests
- **Rate Limiting**: Implement rate limiting on backend endpoints