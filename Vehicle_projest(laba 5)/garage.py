from models.vehicle import Vehicle

class Garage:
    def __init__(self):
        self.vehicles = []

    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)

    def remove_vehicle(self, vehicle):
        self.vehicles.remove(vehicle)

    def show_all(self):
        if not self.vehicles:
            print("Гараж пуст")
        for vehicle in self.vehicles:
            print(vehicle.get_info())
        return

    def find_by_brand(self, brand):
        found = [v for v in self.vehicles if v.brand.lower() == brand.lower()]
        return found

    
    
    