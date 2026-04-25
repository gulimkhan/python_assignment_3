import os
import csv
import json


# =========================
# CLASS 1 — FileManager
# =========================
class FileManager:

    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print("Checking file...")
        if not os.path.exists(self.filename):
            print(f"Error: {self.filename} not found.")
            return False
        print(f"File found: {self.filename}")
        return True

    def create_output_folder(self, folder='output'):
        print("Checking output folder...")
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Output folder created: {folder}/")
        else:
            print(f"Output folder already exists: {folder}/")


# =========================
# CLASS 2 — DataLoader
# =========================
class DataLoader:

    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data...")
        try:
            with open(self.filename, encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    self.students.append(row)
        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found.")
            return []
        except Exception as e:
            print("Error reading file:", e)
            return []

        print(f"Data loaded successfully: {len(self.students)} students")
        return self.students

    def preview(self, n=5):
        print("First 5 rows:")
        print("------------------------------")
        for i in range(n):
            s = self.students[i]
            print(f"{s['student_id']} | {s['age']} | {s['gender']} | {s['country']} | GPA: {s['GPA']}")
        print("------------------------------")


# =========================
# CLASS 3 — DataAnalyser
# =========================
class DataAnalyser:

    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):

        gpas = []

        for student in self.students:
            try:
                gpa = float(student["GPA"])
                gpas.append(gpa)
            except ValueError:
                print(f"Warning: could not convert value for student {student['student_id']} — skipping row.")
                continue

        # lambda + filter
        high_students = list(filter(lambda s: float(s["GPA"]) > 3.5, self.students))

        avg_gpa = round(sum(gpas) / len(gpas), 2)
        max_gpa = max(gpas)
        min_gpa = min(gpas)

        self.result = {
            "analysis": "GPA Statistics",
            "total_students": len(self.students),
            "average_gpa": avg_gpa,
            "max_gpa": max_gpa,
            "min_gpa": min_gpa,
            "high_performers": len(high_students)
        }

        return self.result

    def print_results(self):
        print("------------------------------")
        print("GPA Analysis")
        print("------------------------------")
        print(f"Total students : {self.result['total_students']}")
        print(f"Average GPA : {self.result['average_gpa']}")
        print(f"Highest GPA : {self.result['max_gpa']}")
        print(f"Lowest GPA : {self.result['min_gpa']}")
        print(f"Students GPA>3.5 : {self.result['high_performers']}")
        print("------------------------------")


# =========================
# CLASS 4 — ResultSaver
# =========================
class ResultSaver:

    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        try:
            with open(self.output_path, "w") as f:
                json.dump(self.result, f, indent=4)
            print("Result saved to output/result.json")
        except Exception as e:
            print("Error saving file:", e)


# =========================
# MAIN
# =========================
def main():

    fm = FileManager("students.csv")

    if not fm.check_file():
        print("Stopping program.")
        return

    fm.create_output_folder()

    dl = DataLoader("students.csv")
    dl.load()
    dl.preview()

    analyser = DataAnalyser(dl.students)
    analyser.analyse()
    analyser.print_results()

    saver = ResultSaver(analyser.result, "output/result.json")
    saver.save_json()


if __name__ == "__main__":
    main()