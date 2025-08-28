
class Vehicle:
    def move(self):
        print("The vehicle is moving...")


class Car(Vehicle):
    def move(self):
        print("Car is driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Plane is flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Boat is sailing ⛵")

class Bike(Vehicle):
    def move(self):
        print("Bike is cycling 🚴")


vehicles = [Car(), Plane(), Boat(), Bike()]
for v in vehicles:
    v.move()
