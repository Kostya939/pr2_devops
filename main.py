from csv_to_json_converter import CsvToJsonConverter
from json_reader import JsonReader
from student_finder import StudentFinder
import sys

DEFAULT_CSV_URL = "https://informer.com.ua/dut/python/import/st_gt.csv".strip()

def run_with_default(csv_url=DEFAULT_CSV_URL, json_path="students_data.json", surname_to_find=None):
    try:
        print(f"Використовую CSV: {csv_url}")
        converter = CsvToJsonConverter()
        converter.read_and_convert(csv_url, json_path)
    except Exception as e:
        print("Помилка при завантаженні або конвертації CSV:", e)
        print("Спробуй локальний файл або перевір з'єднання з інтернетом.")
        return

    try:
        json_reader = JsonReader()
        data = json_reader.read_data(json_path)
        if not data:
            print("JSON файл порожній або не містить записів.")
            return
        print(f"У JSON знайдено {len(data)} записів. Перші 3:")
        for row in data[:3]:
            print(row)
    except Exception as e:
        print("Помилка при читанні JSON:", e)
        return

    if surname_to_find:
        finder = StudentFinder(json_reader)
        finder.load_data(json_path)
        found = finder.find_students_by_surname(surname_to_find)
        print(f"\nРезультат пошуку за прізвищем '{surname_to_find}':")
        finder.display_students_info(found)

if __name__ == "__main__":
    surname = None
    if len(sys.argv) >= 2:
        surname = sys.argv[1]
    run_with_default(surname_to_find=surname)

