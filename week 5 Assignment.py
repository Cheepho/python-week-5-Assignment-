class smartphone:
    def __init__(Self, brand, model, storage, color, battery=100):
        Self.brand = brand
        Self.model = model
        Self.storage = storage
        Self.color = color
        Self.__battery = battery

    def use_phone(self, hours):
        battery_drain = hours * 10
        if battery_drain > self.__battery:
            print("Not enough battery to use the phone for that long.")
        else:
            self.__battery -= battery_drain
            print(f"Used the phone for {hours} hours. Battery left: {self.__battery}%")

    def charge_phone(self):
        """Fully charge the phone."""
        self.__battery = 100
        print(f"{self.model} is now fully charged.")

    def get_battery_level(self):
        """Return the current battery level."""
        return f"{self.model} has {self.__battery}% battery left."   
    
# Create an instance of the smartphone class
my_phone = smartphone("Apple", "iPhone 13", "128GB", "Black")  





# Base class (optional, just for structure)
class Vehicle:
    def move(self):
        pass   # To be overridden


# Derived classes
class Car(Vehicle):
    def move(self):
        print("Driving on the road!")


class Plane(Vehicle):
    def move(self):
        print("Flying through the sky!")


class Boat(Vehicle):
    def move(self):
        print("Sailing on the water!")


class Bike(Vehicle):
    def move(self):
        print("Pedaling on the path!")


# Demonstration of polymorphism
vehicles = [Car(), Plane(), Boat(), Bike()]

for v in vehicles:
    v.move()   # Same method, different behavior!
