class Car:
    def __init__(self, speed, fuel, distance=0):
        self.speed = speed
        self.fuel = fuel
        self.distance = distance

    def drive(self, hours):
        print("Distance fuel covered b Petrol Car")
        self.distance += self.speed * hours
        self.fuel -= hours * 5
        print(f"Distance: {self.distance}, Fuel: {self.fuel}")


class ElectricCar(Car):
    def __init__(self, speed, battery, distance=0):
        super().__init__(speed, fuel=0, distance=distance)
        self.battery = battery

    def drive(self, hours):
        print(" Distance and fuel covered by Electric car")
        self.distance += self.speed * hours
        self.battery -= hours * 10
        print(f"Distance: {self.distance}, Battery: {self.battery}")


cars = [
    Car(60, 50),
    ElectricCar(70, 100)
]

for car in cars:
    car.drive(2)
