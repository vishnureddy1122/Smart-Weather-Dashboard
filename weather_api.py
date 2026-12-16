import requests


class WeatherAPI:
    def get_weather(self, city):
        if not city.strip():
            raise ValueError('Enter a city name.')
        response = requests.get('https://geocoding-api.open-meteo.com/v1/search', params={'name': city.strip(), 'count': 1, 'language': 'en'}, timeout=10)
        response.raise_for_status()
        locations = response.json().get('results', [])
        if not locations:
            raise ValueError('City not found.')
        location = locations[0]
        response = requests.get('https://api.open-meteo.com/v1/forecast', params={
            'latitude': location['latitude'], 'longitude': location['longitude'],
            'current': 'temperature_2m,relative_humidity_2m,apparent_temperature,wind_speed_10m,weather_code',
            'daily': 'temperature_2m_max,temperature_2m_min,weather_code',
            'timezone': 'auto', 'forecast_days': 7}, timeout=10)
        response.raise_for_status()
        return location, response.json()

    @staticmethod
    def description(code):
        if code == 0:
            return 'Clear sky'
        if code in (1, 2, 3):
            return 'Partly cloudy / overcast'
        if code in (45, 48):
            return 'Fog'
        if code in (51, 53, 55, 56, 57):
            return 'Drizzle'
        if code in (61, 63, 65, 66, 67, 80, 81, 82):
            return 'Rain'
        if code in (71, 73, 75, 77, 85, 86):
            return 'Snow'
        if code in (95, 96, 99):
            return 'Thunderstorm'
        return 'Unknown conditions'
