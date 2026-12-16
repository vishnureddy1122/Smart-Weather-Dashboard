import unittest
from unittest.mock import patch, Mock
from tempfile import TemporaryDirectory
from pathlib import Path
from weather_api import WeatherAPI
from file_manager import FileManager


class WeatherTests(unittest.TestCase):
    def test_empty_city(self):
        with self.assertRaises(ValueError):
            WeatherAPI().get_weather(' ')

    @patch('weather_api.requests.get')
    def test_missing_city(self, get):
        get.return_value.json.return_value = {}
        with self.assertRaises(ValueError):
            WeatherAPI().get_weather('unknown')

    @patch('weather_api.requests.get')
    def test_weather_request(self, get):
        first, second = Mock(), Mock()
        first.json.return_value = {'results': [{'name': 'Test', 'latitude': 1, 'longitude': 2}]}
        second.json.return_value = {'current': {'temperature_2m': 20}}
        get.side_effect = [first, second]
        location, weather = WeatherAPI().get_weather('Test')
        self.assertEqual(location['name'], 'Test')
        self.assertEqual(weather['current']['temperature_2m'], 20)
        self.assertEqual(get.call_count, 2)

    def test_favourites(self):
        with TemporaryDirectory() as folder:
            manager = FileManager(Path(folder) / 'cities.json')
            self.assertEqual(manager.load(), [])
            manager.save(['Hyderabad'])
            self.assertEqual(manager.load(), ['Hyderabad'])

    def test_invalid_file(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / 'cities.json'
            path.write_text('{}')
            with self.assertRaises(ValueError):
                FileManager(path).load()

    def test_csv_export(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / 'forecast.csv'
            FileManager().export(path, 'Test', {'time':['2026-01-01'], 'temperature_2m_min':[10], 'temperature_2m_max':[20], 'weather_code':[0]})
            self.assertIn('Test,2026-01-01,10,20,0', path.read_text())
