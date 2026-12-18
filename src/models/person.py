"""Abstract base class demonstrating abstraction and encapsulation."""

from abc import ABC, abstractmethod

from src.utils.validators import validate_age, validate_email, validate_name


class Person(ABC):
    """A generic person. Attributes are private and validated through properties."""

    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value) -> None:
        self._name = validate_name(value)

    @property
    def age(self) -> int:
        return self._age

    @age.setter
    def age(self, value) -> None:
        self._age = validate_age(value)

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, value) -> None:
        self._email = validate_email(value)

    @abstractmethod
    def role(self) -> str:
        """Return the person's role (implemented by subclasses)."""

    def describe(self) -> str:
        return f"{self.name} ({self.age}) - {self.role()}"
