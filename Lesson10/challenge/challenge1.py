
class DigitalSchool:
    def __init__(self, name, city, state, courses):
        self.__name = name
        self.__city = city
        self.__state = state
        self.__courses = courses
        self.__teachers = []
        self.__students = []

    # Getters and Setters
    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name

    def get_city(self):
        return self.__city

    def set_city(self, city):
        self.__city = city

    def get_state(self):
        return self.__state

    def set_state(self, state):
        self.__state = state

    def get_courses(self):
        return self.__courses

    def set_courses(self, courses):
        self.__courses = courses

    # Feature 1: Add a new course
    def add_course(self, course):
        if course not in self.__courses:
            self.__courses.append(course)
            print(f"{course} has been added successfully!")
        else:
            print(f"{course} already exists!")

    # Feature 2: Remove a course
    def remove_course(self, course):
        if course in self.__courses:
            self.__courses.remove(course)
            print(f"{course} has been removed!")
        else:
            print("Course not found!")

    # Feature 3: Add a teacher
    def add_teacher(self, teacher):
        self.__teachers.append(teacher)
        print(f"Teacher {teacher} has been added!")

    # Feature 4: Show all teachers
    def show_teachers(self):
        return self.__teachers

    # Feature 5: Register a student
    def register_student(self, student):
        if student not in self.__students:
            self.__students.append(student)
            print(f"Student {student} registered successfully!")
        else:
            print("Student is already registered!")

    # Feature 6: Show all students
    def show_students(self):
        return self.__students

    # Feature 7: Show school information
    def show_school_info(self):
        return {
            "Name": self.__name,
            "City": self.__city,
            "State": self.__state,
            "Courses": self.__courses,
            "Teachers": self.__teachers,
            "Students": self.__students
        }

    def organize_hackathon(self):
        print("The school is organizing a hackathon!")


class DS_Prishtina(DigitalSchool):

    def __init__(self, name, city, state, courses, student_number):
        super().__init__(name, city, state, courses)
        self.__student_number = student_number

    # Feature 8: Spring Code Fest
    def SCF(self):
        print("Spring Code Fest is organized in DS_Prishtina!")

    # Feature 9: Hackathon
    def organize_hackathon(self):
        print("DS_Prishtina is organizing a hackathon!")

    # Feature 10: Get student number
    def get_student_number(self):
        return self.__student_number

    def set_student_number(self, student_number):
        self.__student_number = student_number

    # Feature 11: Calculate students per course
    def students_per_course(self):
        if len(self.get_courses()) == 0:
            return 0
        return self.__student_number / len(self.get_courses())

    # Feature 12: Scholarship program
    def scholarship_program(self):
        print("DS_Prishtina offers scholarships to talented students!")

    # Feature 13: Organize a programming competition
    def programming_competition(self):
        print("A programming competition is organized at DS_Prishtina!")

    # Feature 14: Display full information
    def show_school_info(self):
        info = super().show_school_info()
        info["Student Number"] = self.__student_number
        return info


# Create object
school1 = DS_Prishtina(
    "Digital School",
    "Prishtina",
    "Kosovo",
    ["Python", "PHP", "HTML", "CSS"],
    250
)

# Test features
school1.SCF()
school1.organize_hackathon()

school1.add_course("JavaScript")
school1.remove_course("PHP")

school1.add_teacher("Arta")
school1.add_teacher("Blerim")

school1.register_student("Student 1")
school1.register_student("Student 2")

school1.scholarship_program()
school1.programming_competition()

print("Student number:", school1.get_student_number())
print("Students per course:", school1.students_per_course())

print("\nSchool Information:")
print(school1.show_school_info())

print("\nTeachers:")
print(school1.show_teachers())

print("\nStudents:")
print(school1.show_students())
