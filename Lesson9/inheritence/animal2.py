class Animal:
    def __init__(self, name):
        self.name = name

    def sound(self):
        print("some generic animal sound")

    def description(self):
        print(f"this is a animal named{self.name}")


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def sound(self):
        print("woof,woof.")

    def description(self):
        super().description()
        print(f"breed:{self.breed}")


class Cat(Animal):
    def __init__(self, name, coulor):
        super().__init__(name)
        self.coulor = coulor

    def sound(self):
        print("meow meow.")

    def description(self):
        super().description()
        print(f"coulor:{self.coulor}")


animal = Animal("generic animal")

animal.sound()

animal.description()

dog = Dog("REX", "golden retriver")

dog.sound()

dog.description()

cat = Cat("whiskers", "black")

cat.sound()

cat.description()

