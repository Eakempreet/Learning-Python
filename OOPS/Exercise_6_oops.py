class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def start_engine(self):
        print("Vehicle getting started")
        return None


class Car(Vehicle):
    def __init__(self, make, model, year, seats):
        super().__init__(make, model, year)
        self.seats = seats

    def start_engine(self):
        print("Car engine started")
        return None


class Motorcycle(Vehicle):
    def __init__(self, make, model, year, has_sidecar):
        super().__init__(make, model, year)
        self.has_sidecar = has_sidecar

    def start_engine(self):
        print("Motorcycle engine started")
        return None


class Truck(Vehicle):
    def __init__(self, make, model, year, cargo_capacity):
        super().__init__(make, model, year)
        self.cargo_capacity = cargo_capacity

    def start_engine(self):
        print("Truck engine started")
        return None


class Garage:

    def __init__(self, vehicles=None):
        self.vehicles = vehicles if vehicles else []

    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)
        return self.vehicles

    def start_all_engines(self):
        for vehicle in self.vehicles:
            vehicle.start_engine()
        return None

    def list_all_vehicles(self):
        for vehicle in self.vehicles:
            print(
                f'Maker: {vehicle.make}, Model: {vehicle.model}, Year: {vehicle.year}')

        return None


car1 = Car("Porche", "911 GTR", "2025", 4)
motorcycle1 = Motorcycle("Kawazaki", "H2R", "2024", False)
truck1 = Truck("Mercedez", "Bigbull", "2020", 1000)

print(f"Maker: {car1.make}, Model: {car1.model}, Year: {car1.year}")
print(
    f"Maker: {motorcycle1.make}, Model: {motorcycle1.model}, Year: {motorcycle1.year}")
print(f"Maker: {truck1.make}, Model: {truck1.model}, Year: {truck1.year}")
print()

car1.start_engine()
motorcycle1.start_engine()
truck1.start_engine()
print()

garage = Garage()
garage.add_vehicle(car1)
garage.add_vehicle(motorcycle1)
garage.add_vehicle(truck1)

print(garage.vehicles)
print()

garage.list_all_vehicles()
print()

car1.year = 2026
truck1.cargo_capacity = 1200

print(car1.seats)
print(motorcycle1.has_sidecar)
print(truck1.cargo_capacity)

print(len(garage.vehicles))

print(isinstance(car1, Car))
print(isinstance(truck1, Vehicle))
