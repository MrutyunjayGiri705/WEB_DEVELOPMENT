"""Business logic for managing students."""

from typing import Dict, List, Optional

from src.exceptions import (
    DuplicateStudentError,
    StorageError,
    StudentNotFoundError,
)
from src.models import Student
from src.services.storage_service import JsonStorage
from src.utils.validators import validate_student_id


class StudentService:
    UPDATABLE = ("name", "age", "email", "course", "marks")

    def __init__(self, storage: Optional[JsonStorage] = None, autosave: bool = True):
        self._students: Dict[str, Student] = {}
        self._storage = storage
        self._autosave = autosave

    # ---- persistence ----
    def load(self) -> int:
        """Load students from storage. Returns the number of skipped bad records."""
        if self._storage is None:
            raise StorageError("No storage configured.")
        loaded: Dict[str, Student] = {}
        skipped = 0
        for record in self._storage.load():
            try:
                student = Student.from_dict(record)
            except Exception:  # any malformed record is skipped, not fatal
                skipped += 1
                continue
            loaded[student.student_id] = student
        self._students = loaded
        return skipped

    def save(self) -> None:
        if self._storage is None:
            raise StorageError("No storage configured.")
        self._storage.save(s.to_dict() for s in self.list_all())

    def _persist(self) -> None:
        if self._autosave and self._storage is not None:
            self.save()

    # ---- helpers ----
    def next_id(self) -> str:
        numbers = [int(sid[1:]) for sid in self._students]
        return f"S{(max(numbers) + 1 if numbers else 1):03d}"

    def _check_email_free(self, email: str, ignore_id: Optional[str] = None) -> None:
        for student in self._students.values():
            if student.email == email and student.student_id != ignore_id:
                raise DuplicateStudentError(f"Email '{email}' is already registered.")

    # ---- CRUD ----
    def add_student(self, name, age, email, course, marks=0.0, student_id=None) -> Student:
        student_id = validate_student_id(student_id) if student_id else self.next_id()
        if student_id in self._students:
            raise DuplicateStudentError(f"Student ID '{student_id}' already exists.")
        student = Student(student_id, name, age, email, course, marks)
        self._check_email_free(student.email)
        self._students[student_id] = student
        self._persist()
        return student

    def get_student(self, student_id) -> Student:
        key = validate_student_id(student_id)
        try:
            return self._students[key]
        except KeyError:
            raise StudentNotFoundError(key) from None

    def update_student(self, student_id, **changes) -> Student:
        current = self.get_student(student_id)
        data = current.to_dict()
        data.update({k: v for k, v in changes.items() if k in self.UPDATABLE and v is not None})
        updated = Student.from_dict(data)  # validates everything before we commit
        self._check_email_free(updated.email, ignore_id=current.student_id)
        self._students[updated.student_id] = updated
        self._persist()
        return updated

    def delete_student(self, student_id) -> Student:
        student = self.get_student(student_id)
        del self._students[student.student_id]
        self._persist()
        return student

    def list_all(self) -> List[Student]:
        return [self._students[key] for key in sorted(self._students)]

    def search(self, query: str) -> List[Student]:
        """Case-insensitive match on ID, name, course or email."""
        needle = query.strip().lower()
        if not needle:
            return []
        return [
            s for s in self.list_all()
            if needle in s.student_id.lower()
            or needle in s.name.lower()
            or needle in s.course.lower()
            or needle in s.email
        ]

    def __len__(self) -> int:
        return len(self._students)
