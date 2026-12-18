"""Custom exceptions used across the application."""


class StudentManagementError(Exception):
    """Base class for all application-specific errors."""


class ValidationError(StudentManagementError):
    """Raised when user input fails validation."""


class StudentNotFoundError(StudentManagementError):
    """Raised when a student ID does not exist."""

    def __init__(self, student_id):
        super().__init__(f"No student found with ID '{student_id}'.")
        self.student_id = student_id


class DuplicateStudentError(StudentManagementError):
    """Raised when a student ID or email already exists."""


class StorageError(StudentManagementError):
    """Raised when reading or writing data files fails."""
