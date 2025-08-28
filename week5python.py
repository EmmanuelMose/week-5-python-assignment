
# Activity 1:


# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"Device: {self.brand} {self.model}"


# Child class (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        super().__init__(brand, model)  # Initialize parent attributes
        self.os = os
        self.storage = storage

    def device_info(self):
        return f"Smartphone: {self.brand} {self.model}, OS: {self.os}, Storage: {self.storage}GB"

    def make_call(self, number):
        return f"📞 Calling {number} from {self.brand} {self.model}..."


# Another child class
class Tablet(Device):
    def __init__(self, brand, model, screen_size):
        super().__init__(brand, model)
        self.screen_size = screen_size

    def device_info(self):
        return f"Tablet: {self.brand} {self.model}, Screen Size: {self.screen_size} inches"


# Test Assignment 1
phone = Smartphone("Samsung", "Galaxy S24", "Android", 256)
tablet = Tablet("Apple", "iPad Pro", 12.9)

print("=== Assignment 1 Output ===")
print(phone.device_info())
print(phone.make_call("123-456-7890"))
print(tablet.device_info())



# Activity 2: Polymorphism Challenge 🎭


class Vehicle:
    def move(self):
        print("The vehicle is moving...")

class Car(Vehicle):
    def move(self):
        print("🚗 Driving on the road...")

class Plane(Vehicle):
    def move(self):
        print("✈️ Flying in the sky...")

class Boat(Vehicle):
    def move(self):
        print("🚤 Sailing on the water...")


# Test Activity 2
print("\n=== Activity 2 Output ===")
vehicles = [Car(), Plane(), Boat()]
for v in vehicles:
    v.move()
