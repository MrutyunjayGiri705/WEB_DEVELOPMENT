import unittest

from src.exceptions import ValidationError
from src.utils import validators as v


class ValidatorTests(unittest.TestCase):
    def test_name_is_cleaned(self):
        self.assertEqual(v.validate_name("  alice   smith "), "Alice Smith")

    def test_bad_names(self):
        for bad in ("", "A", "12345", "Bob@"):
            with self.assertRaises(ValidationError):
                v.validate_name(bad)

    def test_age(self):
        self.assertEqual(v.validate_age("20"), 20)
        for bad in ("abc", "5", "150", ""):
            with self.assertRaises(ValidationError):
                v.validate_age(bad)

    def test_email(self):
        self.assertEqual(v.validate_email(" Test@Example.com "), "test@example.com")
        for bad in ("nope", "a@b", "@x.com"):
            with self.assertRaises(ValidationError):
                v.validate_email(bad)

    def test_marks(self):
        self.assertEqual(v.validate_marks("85.5"), 85.5)
        for bad in ("-1", "101", "x"):
            with self.assertRaises(ValidationError):
                v.validate_marks(bad)

    def test_student_id(self):
        self.assertEqual(v.validate_student_id("s001"), "S001")
        with self.assertRaises(ValidationError):
            v.validate_student_id("001")


if __name__ == "__main__":
    unittest.main()
