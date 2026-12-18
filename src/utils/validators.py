"""Reusable input validators. Each returns the cleaned value or raises ValidationError."""

import re

from src.exceptions import ValidationError

EMAIL_PATTERN = re.compile(r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$")
NAME_PATTERN = re.compile(r"^[A-Za-z][A-Za-z .'-]*$")
MIN_AGE = 15
MAX_AGE = 100


def validate_name(value) -> str:
    name = " ".join(str(value).split())
    if len(name) < 2 or not NAME_PATTERN.match(name):
        raise ValidationError(
            "Name must be at least 2 characters and contain only letters, "
            "spaces, dots, hyphens or apostrophes."
        )
    return name.title()


def validate_age(value) -> int:
    try:
        age = int(str(value).strip())
    except ValueError:
        raise ValidationError("Age must be a whole number.") from None
    if not MIN_AGE <= age <= MAX_AGE:
        raise ValidationError(f"Age must be between {MIN_AGE} and {MAX_AGE}.")
    return age


def validate_email(value) -> str:
    email = str(value).strip().lower()
    if not EMAIL_PATTERN.match(email):
        raise ValidationError("Enter a valid email address (e.g. name@example.com).")
    return email


def validate_course(value) -> str:
    course = " ".join(str(value).split())
    if len(course) < 2:
        raise ValidationError("Course name must be at least 2 characters.")
    return course


def validate_marks(value) -> float:
    try:
        marks = float(str(value).strip())
    except ValueError:
        raise ValidationError("Marks must be a number.") from None
    if not 0 <= marks <= 100:
        raise ValidationError("Marks must be between 0 and 100.")
    return round(marks, 2)


def validate_student_id(value) -> str:
    student_id = str(value).strip().upper()
    if not re.fullmatch(r"S\d{3,}", student_id):
        raise ValidationError("Student ID must look like S001.")
    return student_id
