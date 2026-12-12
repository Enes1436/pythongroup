class DigitalSchool:
    def __init__(self, name, city, state, courses ):
        self.__name = name
        self.__city = city
        self.__state = state
        self.__courses = courses

    
    def get_name(self):
        return self.__name

    def set_name(self , name)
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

    def show_school_info(self):
        return{
            "Name": self.__name
            "City": self.__city
            "State": self.__state
            "Courses": self.__courses
        }
    def organize_hackathon(self):
        pass

class DS_Prishtina(DigitalSchool):
    def __init__(self, name, city, state, courses, student_number):
        super().__init__(name, city, state, courses)
        self.__student_number = student_number

    def SCF(self):
        print("Spring Code Fest is organized in DS_Prishtina!")

    def organize_hackathon(self):
        print("DS_Prishtina is organizing a hackathon!")

    def student_number(self):
        return self.__student_number

school1 = DS_Prishtina(
    "Digital School",
    "Prishtina",
    "Kosovo",
    ["Python", "PHP", "HTML", "CSS"],
    250
)

school1.SCF()

school1.organize_hackathon()

print(school1.show_school_info())

print("The number of student of student in DS_Prishtina is", school1.get_student_number())