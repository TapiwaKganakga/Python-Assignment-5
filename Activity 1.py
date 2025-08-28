# Base class
class Superhero:
    def __init__(self, name, power, city):
        self.name = name
        self.power = power
        self.city = city

    def show_info(self):
        print(f"{self.name} protects {self.city} and has the power: {self.power}")

    def fight_crime(self):
        print(f"{self.name} is fighting crime in {self.city}!")

# Inherited class (with extra attributes and method)
class FlyingSuperhero(Superhero):
    def __init__(self, name, power, city, flight_speed):
        super().__init__(name, power, city)
        self.__flight_speed = flight_speed  # Encapsulation: private attribute

    def fly(self):
        print(f"{self.name} is flying at {self.__flight_speed} km/h!")

    # Getter for flight_speed
    def get_flight_speed(self):
        return self.__flight_speed

    # Setter for flight_speed
    def set_flight_speed(self, speed):
        if speed > 0:
            self.__flight_speed = speed
        else:
            print("Flight speed must be positive!")

# Create objects
hero1 = Superhero("ShadowStrike", "Invisibility", "Gotham")
hero2 = FlyingSuperhero("SkyBlaze", "Fire Manipulation", "Metropolis", 500)

# Use methods
hero1.show_info()
hero1.fight_crime()

hero2.show_info()
hero2.fight_crime()
hero2.fly()
print(f"{hero2.name}'s flight speed is {hero2.get_flight_speed()} km/h")
