import csv
import os
import requests
from io import StringIO
from data_reader import DataReader

class CsvReader(DataReader):
    def read_data(self, path):
        if isinstance(path, str) and path.startswith(('http://', 'https://')):
            resp = requests.get(path, timeout=10)
            resp.raise_for_status()
            text = resp.content.decode('utf-8-sig', errors='replace')
            fp = StringIO(text)
            reader = csv.DictReader(fp, delimiter=',')
            return list(reader)
        else:
            if not os.path.exists(path):
                raise FileNotFoundError(f"CSV файл не знайдено: {path}")
            with open(path, 'r', encoding='utf-8-sig') as f:
                reader = csv.DictReader(f, delimiter=',')
                return list(reader)


