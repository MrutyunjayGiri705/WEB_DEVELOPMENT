import tempfile
import unittest
from pathlib import Path

from src.exceptions import (
    DuplicateStudentError,
    StorageError,
    StudentNotFoundError,
    ValidationError,
)
from src.models import Student
from src.services import JsonStorage, StudentService


class StudentServiceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "data.json"
        self.service = StudentService(JsonStorage(self.path))

    def tearDown(self):
        self.tmp.cleanup()

    def _add(self, name="Alice Smith", email="alice@example.com", course="Python"):
        return self.service.add_student(name, 20, email, course, 88)

    def test_add_generates_sequential_ids(self):
        self.assertEqual(self._add().student_id, "S001")
        self.assertEqual(self._add("Bob Jones", "bob@example.com").student_id, "S002")

    def test_duplicate_email_rejected(self):
        self._add()
        with self.assertRaises(DuplicateStudentError):
            self._add("Other Person")

    def test_invalid_input_rejected(self):
        with self.assertRaises(ValidationError):
            self.service.add_student("A", 20, "a@b.com", "Python")
        self.assertEqual(len(self.service), 0)

    def test_get_missing_student(self):
        with self.assertRaises(StudentNotFoundError):
            self.service.get_student("S999")

    def test_update_changes_only_given_fields(self):
        self._add()
        updated = self.service.update_student("S001", course="Django", marks=None)
        self.assertEqual(updated.course, "Django")
        self.assertEqual(updated.marks, 88.0)

    def test_failed_update_leaves_record_unchanged(self):
        self._add()
        with self.assertRaises(ValidationError):
            self.service.update_student("S001", age=500)
        self.assertEqual(self.service.get_student("S001").age, 20)

    def test_delete(self):
        self._add()
        self.service.delete_student("S001")
        self.assertEqual(len(self.service), 0)

    def test_search(self):
        self._add()
        self._add("Bob Jones", "bob@example.com", "Java")
        self.assertEqual([s.name for s in self.service.search("java")], ["Bob Jones"])
        self.assertEqual(self.service.search("   "), [])

    def test_persistence_round_trip(self):
        self._add()
        fresh = StudentService(JsonStorage(self.path))
        self.assertEqual(fresh.load(), 0)
        self.assertEqual(fresh.get_student("S001").name, "Alice Smith")

    def test_corrupt_json_raises_storage_error(self):
        self.path.write_text("{not json", encoding="utf-8")
        with self.assertRaises(StorageError):
            StudentService(JsonStorage(self.path)).load()

    def test_invalid_records_are_skipped_on_load(self):
        self.path.write_text('[{"student_id": "S001"}]', encoding="utf-8")
        service = StudentService(JsonStorage(self.path))
        self.assertEqual(service.load(), 1)
        self.assertEqual(len(service), 0)

    def test_missing_file_loads_empty(self):
        self.assertEqual(self.service.load(), 0)
        self.assertEqual(len(self.service), 0)


class StudentModelTests(unittest.TestCase):
    def test_grade_boundaries(self):
        cases = {95: "A+", 85: "A", 75: "B", 65: "C", 55: "D", 10: "F"}
        for marks, grade in cases.items():
            s = Student("S001", "Alice Smith", 20, "a@b.com", "Python", marks)
            self.assertEqual(s.grade, grade)

    def test_polymorphic_describe(self):
        s = Student("S001", "Alice Smith", 20, "a@b.com", "Python")
        self.assertIn("Student", s.describe())

    def test_student_id_is_read_only(self):
        s = Student("S001", "Alice Smith", 20, "a@b.com", "Python")
        with self.assertRaises(AttributeError):
            s.student_id = "S002"


if __name__ == "__main__":
    unittest.main()
