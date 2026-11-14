class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def display_info(self):
        print(f"Make:{self.make},model:{self.model},year{self.year}")


class Car(Vehicle):
    def __init__(self, make, model, year, body_style):
        super().__init__(make, model, year)
        self.body_style = body_style


class ElectricCar(Car):
    def __init__(self, make, model, year, body_style, battery_capacity):
        super().__init__(make, model, year, body_style)
        self.battery_capacity = battery_capacity

    def charge(self):
        print("chargeing the electric car")


tesla = ElectricCar("tesla", "cybertruck", 2023, "triangular", 145.8)
tesla.display_info
print("bodystyle:", tesla.body_style)
print("battery capacity", tesla.battery_capacity)


