import json
from csv_reader import CsvReader

class CsvToJsonConverter(CsvReader):
    def convert_to_json(self, path, json_path):
        data = self.read_data(path)
        with open(json_path, 'w', encoding='utf-8') as json_file:
            json.dump(data, json_file, ensure_ascii=False, indent=4)

    def read_and_convert(self, csv_path, json_path):
        self.convert_to_json(csv_path, json_path)
        print(f"Дані з CSV конвертовано в JSON → {json_path}")

