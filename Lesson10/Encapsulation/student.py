class Student:
     def __init__(self, name, age):
       self.__name = name
       self.__age = age

    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name

    def get_age(self, age):
        self.__age = age

    def set_age(self, age):
        self.__age = age

student1 = Student("Elvis",17)
print("Name:", student1get_name())
studen1.set_name("Bob")
print("Updated Name", student1.get_name())

print("Age: ", student1.get_age())
student1.set_age(18)
print("Updated Age", student1.get_age())