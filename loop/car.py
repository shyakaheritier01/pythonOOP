class Car:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def drive(self):
        print(f"The car is driving at {self.speed} km/h")


# Create object (outside class)
car1 = Car("Toyota", 130)

# Call method
car1.drive()