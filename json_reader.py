import json
from data_reader import DataReader
import os

class JsonReader(DataReader):
    def read_data(self, path):
        if not os.path.exists(path):
            raise FileNotFoundError(f"JSON файл не знайдено: {path}")
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def display_data(self, path):
        data = self.read_data(path)
        print("Дані з JSON:")
        for row in data:
            print(row)


