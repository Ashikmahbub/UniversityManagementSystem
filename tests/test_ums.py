
# tests/test_ums.py
from src.ums import Person, Student, Teacher, GraduateStudent, display_role

def test_people_count_and_intro():
    start = Person.get_total_people()
    p = Person("A", 20)
    s = Student("B", 19, "S-1")
    t = Teacher("C", 40, "T-1", "Math")
    g = GraduateStudent("D", 24, "S-2", "Thesis")
    assert Person.get_total_people() == start + 4
    assert "Hi, I am A, 20 years old." == p.introduce()
    assert "I am Professor C, teaching Math." == t.introduce()

def test_student_encapsulation_and_methods():
    s = Student("E", 21, "S-3", ["Algo"], 3.5)
    s.enroll_course("DB")
    assert "DB" in s.show_courses()
    assert s.gpa == 3.5
    try:
        s.gpa = 4.1
    except ValueError:
        pass
    else:
        raise AssertionError("GPA validation failed")

def test_static_method_and_polymorphism():
    assert Student.is_valid_id("S-100")
    assert not Student.is_valid_id("100")
    t = Teacher("F", 50, "T-2", "Physics")
    assert "Teacher" in display_role(t)
