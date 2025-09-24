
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

## Submission Options (choose one)
### A) Submit as a GitHub Repository Link
1. Create a new repo on GitHub (no README initially is fine).
2. In terminal:
   ```bash
   cd university_management_system
   git init
   git add .
   git commit -m "Assignment 1: University Management System"
   git branch -M main
   git remote add origin https://github.com/<your-username>/<your-repo>.git
   git push -u origin main
   ```
3. Copy the repository **URL** from GitHub and submit that link.

### B) Submit as a ZIP File
1. Zip this folder (already provided for download if you got this from ChatGPT).
2. Name the file like: `Assignment1_UniversityManagementSystem_<YourName>.zip`
3. Upload the ZIP to your LMS/portal as instructed.

## Notes
- Use Python 3.10+
- No external packages required.
- The `tests/test_ums.py` file contains simple checks you can run with `python3 -m pytest` if you have pytest installed.
