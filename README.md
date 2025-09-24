
# Assignment 1 — University Management System (Python)

This project implements the classes and features requested:

- **Person** (base): `name`, `age`, `introduce()`; class variable count + `get_total_people()`
- **Student** (derived): `student_id`, `course_list`, `enroll_course()`, `show_courses()`; private `__gpa` with property; `is_valid_id()` static method
- **Teacher** (derived): overrides `introduce()`
- **GraduateStudent** (derived from Student): `thesis_title`
- **display_role(person)** function demonstrates polymorphism

## Project Structure
```text
university_management_system/
├─ main.py
├─ src/
│  └─ ums.py
├─ tests/
│  └─ test_ums.py
├─ .gitignore
└─ README.md
```

## Run
```bash
python3 main.py
```
 
