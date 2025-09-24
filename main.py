
# main.py
from src.ums import Person, Student, Teacher, GraduateStudent, display_role

def demo():
    p = Person("Ashik", 30)
    s = Student("Labonno", 20, "S-1001", ["Math"], 3.8)
    t = Teacher("Zayed", 45, "T-501", "Physics")
    g = GraduateStudent("Sam", 24, "S-2002", "Deep Learning for NLP", ["ML"], 3.9)

    s.enroll_course("Physics")
    g.enroll_course("Research Methods")

    print(p.introduce())
    print(s.introduce())
    print(t.introduce())
    print(g.introduce())
    print("---- Polymorphism ----")
    for person in [p, s, t, g]:
        print(display_role(person))
    print("---- Student Courses ----")
    print(f"{s.name}: {s.show_courses()}")
    print(f"{g.name}: {g.show_courses()}")
    print("Total people created:", Person.get_total_people())
    print("GPA via property:", s.gpa)
    try:
        s.gpa = 4.5
    except ValueError as e:
        print("Setting GPA failed as expected:", e)
    print("ID validity:", Student.is_valid_id(s.student_id), Student.is_valid_id("1001"))

if __name__ == "__main__":
    demo()
