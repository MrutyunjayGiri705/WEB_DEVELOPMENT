"""Console helpers: validated prompts and table output."""

from typing import Callable, Iterable, Optional

from src.exceptions import ValidationError


def prompt(label: str, validator: Callable, default: Optional[str] = None):
    """Ask until the validator accepts the input. Blank keeps `default` if given."""
    suffix = f" [{default}]" if default is not None else ""
    while True:
        raw = input(f"{label}{suffix}: ")
        if not raw.strip() and default is not None:
            raw = str(default)
        try:
            return validator(raw)
        except ValidationError as error:
            print(f"  ! {error}")


def prompt_optional(label: str, validator: Callable):
    """Like prompt, but a blank answer returns None (meaning 'keep current value')."""
    while True:
        raw = input(f"{label} (blank to keep): ")
        if not raw.strip():
            return None
        try:
            return validator(raw)
        except ValidationError as error:
            print(f"  ! {error}")


def confirm(question: str) -> bool:
    return input(f"{question} (y/n): ").strip().lower() in {"y", "yes"}


def print_students(students: Iterable) -> None:
    rows = list(students)
    if not rows:
        print("  No students to display.")
        return
    header = f"{'ID':<7}{'Name':<22}{'Age':<5}{'Course':<20}{'Marks':<8}{'Grade':<6}Email"
    print(header)
    print("-" * (len(header) + 15))
    for s in rows:
        print(
            f"{s.student_id:<7}{s.name[:20]:<22}{s.age:<5}{s.course[:18]:<20}"
            f"{s.marks:<8.1f}{s.grade:<6}{s.email}"
        )
    print(f"\n  Total: {len(rows)} student(s)")
