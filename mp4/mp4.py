import os
import json

FILE_NAME = "records.json"

class Student:
    def __init__(self, name: str, q1: int, q2: int, q3: int):
        self.name = name
        self.q1 = q1
        self.q2 = q2
        self.q3 = q3
        self.avg = self._compute_avg()

    def _compute_avg(self) -> float:
        return (self.q1 + self.q2 + self.q3) / 3

    def update_grades(self, q1: int, q2: int, q3: int):
        self.q1 = q1
        self.q2 = q2
        self.q3 = q3
        self.avg = self._compute_avg()

    @property
    def remarks(self) -> str:
        return "Passed" if self.avg >= 75 else "Failed"

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "q1": self.q1,
            "q2": self.q2,
            "q3": self.q3,
            "avg": self.avg
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Student":
        return cls(data["name"], data["q1"], data["q2"], data["q3"])


class StudentRecordSystem:
    def __init__(self):
        self.students: list[Student] = []
        self.load_records()

    # File Handling

    def save_records(self):
        with open(FILE_NAME, "w") as f:
            json.dump([s.to_dict() for s in self.students], f, indent=4)

    def load_records(self):
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as f:
                try:
                    data = json.load(f)
                    self.students = [Student.from_dict(s) for s in data]
                except json.JSONDecodeError:
                    print("Warning: records.json is corrupted. Starting fresh.")
                    self.students = []

    # Helper

    def _find_student(self, name: str) -> Student | None:
        for s in self.students:
            if s.name == name:
                return s
        return None

    # CRUD Operations

    def add_record(self):
        print("\n- - - Add Student - - -")
        name = input("Enter student name: ")
        if self._find_student(name):
            print(f"Student '{name}' is already on the record!")
            return
        q1 = int(input("Enter Quiz 1: "))
        q2 = int(input("Enter Quiz 2: "))
        q3 = int(input("Enter Quiz 3: "))
        self.students.append(Student(name, q1, q2, q3))
        print(f"Record of '{name}' added successfully.")

    def delete_record(self):
        print("\n- - - Delete Student Record - - -")
        if not self.students:
            print("No records found.")
            return
        name = input("Enter student name to delete: ")
        student = self._find_student(name)
        if student:
            self.students.remove(student)
            print(f"Record of '{name}' deleted.")
        else:
            print(f"Error: Student '{name}' not found.")

    def update_record(self):
        print("\n- - - Update Student Record - - -")
        if not self.students:
            print("No records found.")
            return
        name = input("Enter student name: ")
        student = self._find_student(name)
        if student:
            q1 = int(input("Update Quiz 1: "))
            q2 = int(input("Update Quiz 2: "))
            q3 = int(input("Update Quiz 3: "))
            student.update_grades(q1, q2, q3)
            print(f"Record of '{name}' updated successfully.")
        else:
            print(f"Error: Student '{name}' not found.")

    def display_records(self):
        print("\n- - - Student Records - - -")
        if not self.students:
            print("No records found.")
            return
        print(f"{'Name':<20} {'Average':<10} {'Remarks'}")
        print("-" * 45)
        for s in self.students:
            print(f"{s.name:<20} {s.avg:<10.2f} {s.remarks}")

    # Menu

    def _menu(self) -> int:
        print("\n===== Student Record System =====")
        print("1. Add Record")
        print("2. Delete Record")
        print("3. Update Record")
        print("4. Display Records")
        print("5. Exit")
        return int(input("Enter your choice (1-5): ").strip())

    def run(self):
        while True:
            match self._menu():
                case 1:
                    self.add_record()
                case 2:
                    self.delete_record()
                case 3:
                    self.update_record()
                case 4:
                    self.display_records()
                case 5:
                    self.save_records()
                    print("Records saved. Exiting program.")
                    break
                case _:
                    print("Invalid choice. Please enter 1-5.")


if __name__ == "__main__":
    StudentRecordSystem().run()