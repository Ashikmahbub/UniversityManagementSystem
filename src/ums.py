
 
from __future__ import annotations

class Person:
    """Base class representing a person in the university."""
    _total_people: int = 0   

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person._total_people += 1

    def introduce(self) -> str:
        return f"Hi, I am {self.name}, {self.age} years old."

    @classmethod
    def get_total_people(cls) -> int:
        """Return how many Person (and subclasses) objects were created."""
        return cls._total_people


class Student(Person):
    """Student derived from Person with encapsulated GPA."""
    def __init__(self, name: str, age: int, student_id: str, course_list=None, gpa: float = 0.0) -> None:
        super().__init__(name, age)
        self.student_id = student_id
        self.course_list = list(course_list) if course_list else []
        self.__gpa: float = 0.0
        self.gpa = gpa   

    def enroll_course(self, course: str) -> None:
        if course not in self.course_list:
            self.course_list.append(course)

    def show_courses(self):
         
        return list(self.course_list)

    @property
    def gpa(self) -> float:
        return self.__gpa

    @gpa.setter
    def gpa(self, value: float) -> None:
        value = float(value)
        if not (0.0 <= value <= 4.0):
            raise ValueError("GPA must be between 0.0 and 4.0")
        self.__gpa = value

    @staticmethod
    def is_valid_id(student_id: str) -> bool:
        return isinstance(student_id, str) and student_id.startswith("S-")


class Teacher(Person):
    def __init__(self, name: str, age: int, employee_id: str, subject: str) -> None:
        super().__init__(name, age)
        self.employee_id = employee_id
        self.subject = subject

    def introduce(self) -> str:
        return f"I am Professor {self.name}, teaching {self.subject}."


class GraduateStudent(Student):
    def __init__(self, name: str, age: int, student_id: str, thesis_title: str, course_list=None, gpa: float = 0.0) -> None:
        super().__init__(name, age, student_id, course_list=course_list, gpa=gpa)
        self.thesis_title = thesis_title


def display_role(person: Person) -> str:
    """Demonstrate polymorphism by handling different subclasses differently."""
    if isinstance(person, Teacher):
        return f"Teacher → {person.name} teaches {person.subject}"
    if isinstance(person, GraduateStudent):
        return f"Graduate Student → {person.name} (Thesis: {person.thesis_title})"
    if isinstance(person, Student):
        return f"Student → {person.name} (ID: {person.student_id})"
    return f"Person → {person.name}"
