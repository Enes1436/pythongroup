class Animal:
    def sound(self):
        print("some generic animal noises")


class Dog(Animal):
    def sound(self):
        print("WOOF WOOF!!!")


class Cat(Animal):
    def sound(self):
        print("meow meow!!!")


animal = Animal()

animal.sound()

dog = Dog()

dog.sound()

cat = Cat()

cat.sound()

