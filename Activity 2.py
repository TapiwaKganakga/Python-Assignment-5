class Vehicle:
    def __init__(self, name):
        self.name = name

    def move(self):
        pass  # Base class defines the interface

class Car(Vehicle):
    def move(self):
        print(f"{self.name} is driving on the road 🚗")

class Plane(Vehicle):
    def move(self):
        print(f"{self.name} is flying in the sky ✈️")

class Boat(Vehicle):
    def move(self):
        print(f"{self.name} is sailing on the water ⛴️")

# Create a list of vehicles
vehicles = [Car("Tesla"), Plane("Boeing 747"), Boat("Titanic")]

# Demonstrate polymorphism
for vehicle in vehicles:
    vehicle.move()
