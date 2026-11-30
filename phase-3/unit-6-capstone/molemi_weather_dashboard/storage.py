"""Saves the user's favourite cities to a JSON file."""

import json
from pathlib import Path

from weather import City


class CityStore:
    def __init__(self, path):
        self.path = Path(path)
        self.cities = self.load()

    def load(self):
        """Read saved cities. A missing or damaged file gives an empty list."""
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                return [City.from_dict(item) for item in json.load(f)]
        except FileNotFoundError:
            return []
        except (json.JSONDecodeError, KeyError, TypeError):
            print(f"Warning: {self.path} is damaged, starting with no saved cities.")
            return []

    def save(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump([c.to_dict() for c in self.cities], f, indent=2)

    def contains(self, city):
        return city in self.cities

    def add(self, city):
        """Add a city. Returns False if it was already saved."""
        if self.contains(city):
            return False
        self.cities.append(city)
        self.save()
        return True

    def remove(self, city):
        if city in self.cities:
            self.cities.remove(city)
            self.save()
