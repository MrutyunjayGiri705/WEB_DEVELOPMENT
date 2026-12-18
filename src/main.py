"""Entry point. Run from the project root with:  python -m src.main"""

from pathlib import Path

from src.exceptions import StudentManagementError
from src.services import JsonStorage, StudentService
from src.services.storage_service import export_csv
from src.utils import validators as v
from src.utils.console import confirm, print_students, prompt, prompt_optional

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "student_data.json"
EXPORT_FILE = PROJECT_ROOT / "src" / "data" / "students_export.csv"

MENU = """
========== Student Management System ==========
 1. Add student
 2. View all students
 3. Search students
 4. Update student
 5. Delete student
 6. Save data to JSON
 7. Load data from JSON
 8. Export to CSV
 0. Exit
===============================================
"""


def add_student(service: StudentService) -> None:
    print("\n-- Add Student --")
    name = prompt("Name", v.validate_name)
    age = prompt("Age", v.validate_age)
    email = prompt("Email", v.validate_email)
    course = prompt("Course", v.validate_course)
    marks = prompt("Marks (0-100)", v.validate_marks, default="0")
    student = service.add_student(name, age, email, course, marks)
    print(f"  ✓ Added {student.name} with ID {student.student_id}.")


def search_students(service: StudentService) -> None:
    query = input("Search by ID, name, course or email: ")
    print_students(service.search(query))


def update_student(service: StudentService) -> None:
    student = service.get_student(prompt("Student ID to update", v.validate_student_id))
    print(f"  Current: {student.describe()}")
    changes = {
        "name": prompt_optional("New name", v.validate_name),
        "age": prompt_optional("New age", v.validate_age),
        "email": prompt_optional("New email", v.validate_email),
        "course": prompt_optional("New course", v.validate_course),
        "marks": prompt_optional("New marks", v.validate_marks),
    }
    service.update_student(student.student_id, **changes)
    print("  ✓ Student updated.")


def delete_student(service: StudentService) -> None:
    student = service.get_student(prompt("Student ID to delete", v.validate_student_id))
    if confirm(f"Delete {student.name} ({student.student_id})?"):
        service.delete_student(student.student_id)
        print("  ✓ Student deleted.")
    else:
        print("  Cancelled.")


def load_data(service: StudentService) -> None:
    skipped = service.load()
    print(f"  ✓ Loaded {len(service)} student(s).")
    if skipped:
        print(f"  ! Skipped {skipped} invalid record(s).")


def export_data(service: StudentService) -> None:
    count = export_csv(EXPORT_FILE, (s.to_dict() for s in service.list_all()))
    print(f"  ✓ Exported {count} student(s) to {EXPORT_FILE.relative_to(PROJECT_ROOT)}")


def run() -> None:
    service = StudentService(JsonStorage(DATA_FILE))
    try:
        load_data(service)
    except StudentManagementError as error:
        print(f"  ! Could not load saved data: {error}")

    while True:
        print(MENU)
        try:
            choice = input("Choose an option: ").strip()
            match choice:
                case "1":
                    add_student(service)
                case "2":
                    print_students(service.list_all())
                case "3":
                    search_students(service)
                case "4":
                    update_student(service)
                case "5":
                    delete_student(service)
                case "6":
                    service.save()
                    print("  ✓ Data saved.")
                case "7":
                    load_data(service)
                case "8":
                    export_data(service)
                case "0":
                    print("Goodbye!")
                    return
                case _:
                    print("  ! Invalid option. Choose a number from the menu.")
        except StudentManagementError as error:
            print(f"  ! {error}")
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            return


if __name__ == "__main__":
    run()
