"""Student model (inherits from Person)."""

from src.models.person import Person
from src.utils.validators import validate_course, validate_marks, validate_student_id


class Student(Person):
    def __init__(self, student_id, name, age, email, course, marks=0.0):
        super().__init__(name, age, email)
        self._student_id = validate_student_id(student_id)
        self.course = course
        self.marks = marks

    @property
    def student_id(self) -> str:
        return self._student_id  # read-only

    @property
    def course(self) -> str:
        return self._course

    @course.setter
    def course(self, value) -> None:
        self._course = validate_course(value)

    @property
    def marks(self) -> float:
        return self._marks

    @marks.setter
    def marks(self, value) -> None:
        self._marks = validate_marks(value)

    @property
    def grade(self) -> str:
        for cutoff, letter in ((90, "A+"), (80, "A"), (70, "B"), (60, "C"), (50, "D")):
            if self._marks >= cutoff:
                return letter
        return "F"

    def role(self) -> str:  # polymorphism: overrides Person.role
        return "Student"

    def to_dict(self) -> dict:
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "email": self.email,
            "course": self.course,
            "marks": self.marks,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Student":
        return cls(
            data["student_id"], data["name"], data["age"],
            data["email"], data["course"], data.get("marks", 0.0),
        )

    def __repr__(self) -> str:
        return f"Student({self.student_id!r}, {self.name!r}, course={self.course!r})"
