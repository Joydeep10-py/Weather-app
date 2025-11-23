# Weather App

A simple and intuitive desktop weather application built with Python and Tkinter that displays current weather conditions for any city worldwide.

## Features

- Real-time weather data from OpenWeatherMap API
- Temperature display in Fahrenheit
- Humidity percentage
- Weather description
- Dynamic background colors based on weather conditions
- Clean and user-friendly interface

## Prerequisites

Before running the application, ensure you have the following installed:

- Python 3.x
- Required Python packages:
  - `tkinter` (usually comes pre-installed with Python)
  - `requests`

## Installation

1. Clone or download this repository to your local machine

2. Install the required package:
```bash
pip install requests
```

## Usage

1. Run the application:
```bash
python weather_app.py
```

2. Enter a city name in the input field (default is "Miami")

3. Click the "Get Weather" button to fetch current weather data

4. The app will display:
   - City name
   - Current temperature in Fahrenheit
   - Humidity percentage
   - Weather description
   - Weather icon

## API Key

The application uses the OpenWeatherMap API. The current API key is included in the code, but for production use, you should:

1. Get your own free API key from [OpenWeatherMap](https://openweathermap.org/api)
2. Replace the `api_key` variable in the code with your key

## Dynamic Background Colors

The app changes its background color based on weather conditions:

- **Sky Blue** (#87CEEB) - Cloudy weather or default
- **Slate Gray** (#778899) - Rainy weather
- **Gold** (#FFD700) - Clear weather

## Error Handling

The application includes error handling for:

- Empty city input
- City not found
- Network connection issues
- General API errors

## Screenshots

The default view shows weather for Miami with a cloudy sky background.

## License

This project is open source and available for personal and educational use.

## Contributing

Feel free to fork this project and submit pull requests for any improvements.

## Troubleshooting

**Issue**: City not found error
- **Solution**: Check the spelling of the city name and try again

**Issue**: Connection error
- **Solution**: Verify your internet connection and ensure the API is accessible

**Issue**: API key expired
- **Solution**: Generate a new API key from OpenWeatherMap and update the code

## Future Enhancements

Possible improvements for future versions:
- Multi-day forecast
- Temperature unit toggle (Fahrenheit/Celsius)
- More detailed weather information
- Save favorite cities
- Weather alerts and notifications
