import csv
import json
from pathlib import Path


class FileManager:
    def __init__(self, path=None):
        self.path = Path(path) if path else Path(__file__).parent / 'data' / 'favourites.json'

    def load(self):
        if not self.path.exists():
            return []
        cities = json.loads(self.path.read_text(encoding='utf-8'))
        if not isinstance(cities, list) or not all(isinstance(city, str) for city in cities):
            raise ValueError('Invalid favourites file.')
        return cities

    def save(self, cities):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(cities, indent=2), encoding='utf-8')

    def export(self, path, city, daily):
        with open(path, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['City', 'Date', 'Minimum (C)', 'Maximum (C)', 'Weather code'])
            for date, low, high, code in zip(daily['time'], daily['temperature_2m_min'], daily['temperature_2m_max'], daily['weather_code']):
                writer.writerow([city, date, low, high, code])
