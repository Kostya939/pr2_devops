class StudentFinder:
    def __init__(self, json_reader):
        self.json_reader = json_reader
        self.data = None

    def load_data(self, path):
        self.data = self.json_reader.read_data(path)

    def find_students_by_surname(self, surname):
        if self.data is None:
            raise ValueError("Дані не завантажено. Викличте load_data() спочатку.")
        # робимо порівняння нечутливим до регістру та пробілів
        return [s for s in self.data if str(s.get('Прізвище','')).strip().lower() == surname.strip().lower()]

    def display_students_info(self, students):
        if not students:
            print("Студентів не знайдено.")
            return
        for student in students:
            pib = f"{student.get('Прізвище','')} {student.get('Ім\'я','')}"
            print(f"ПІБ: {pib}")
            print("Дані:")
            for key, value in student.items():
                print(f"  {key}: {value}")
            print("-----------")

