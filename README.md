<<<<<<< HEAD
# Console-Based Student Management System

**Python Full Stack Development Internship – Task 1**
Python fundamentals, OOP, modular design, file handling, exception handling, Git & GitHub.

A menu-driven console application that lets an administrator manage student records and
persist them to JSON.

## Features

- Add, update, delete and search students
- Display all students in a formatted table (with automatic grade calculation)
- Save to and load from JSON (atomic writes, corrupt-file detection)
- Export records to CSV
- Input validation on every field (name, age, email, course, marks, ID)
- Custom exceptions and graceful error handling (no crashes on bad input or bad files)
- Duplicate ID / email protection
- Unit tests (21 tests, standard library `unittest`)

## Technologies Used

Python 3.13 (3.10+ works), standard library only (`json`, `csv`, `re`, `abc`, `pathlib`, `unittest`), venv, Git, GitHub.

## OOP Concepts Demonstrated

| Concept | Where |
|---|---|
| Abstraction | `Person` is an abstract base class with abstract `role()` |
| Inheritance | `Student(Person)` |
| Encapsulation | Private attributes with validated `@property` setters; read-only `student_id` |
| Polymorphism | `Student.role()` overrides `Person.role()`; `describe()` uses it |
| Classes / Objects / Constructors | `Person`, `Student`, `StudentService`, `JsonStorage` |

## Folder Structure

```
Task-1/
├── src/
│   ├── models/        # Person, Student
│   ├── services/      # StudentService (logic), JsonStorage (files)
│   ├── utils/         # validators, console helpers
│   ├── exceptions/    # custom exception classes
│   ├── data/          # CSV exports are written here
│   └── main.py        # menu / entry point
├── tests/             # unit tests
├── requirements.txt
├── README.md
├── .gitignore
└── student_data.json  # persisted student records
```

## Setup & Run

```bash
# 1. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # macOS / Linux

# 2. Install dependencies (none required; optional dev tools are in requirements.txt)
pip install -r requirements.txt

# 3. Run the app from the project root
python -m src.main
```

## Run the Tests

```bash
python -m unittest discover -s tests -t .
```

## Usage

```
========== Student Management System ==========
 1. Add student          5. Delete student
 2. View all students    6. Save data to JSON
 3. Search students      7. Load data from JSON
 4. Update student       8. Export to CSV
 0. Exit
```

Changes are auto-saved to `student_data.json`; option 6 forces a save and option 7 reloads from disk.

## Screenshots

_Add screenshots here: main menu, add student, student table, search, validation errors._

## Future Enhancements

- Migrate storage from JSON to PostgreSQL (Task 2)
- Expose the service layer through Django / Django REST Framework
- Add authentication (JWT) and role-based access
- React.js frontend, Docker, and CI/CD deployment

## Author

_Your name – Sumerix Global Python Full Stack Internship_
=======
# WEB_DEVELOPMENT
>>>>>>> 4b05fbc4039b038758cdad1f2a858183eeb9c7ca
