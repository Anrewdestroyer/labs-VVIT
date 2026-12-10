from models.vehicle import Vehicle

class Truck(Vehicle):
    def __init__(self, brand: str, model: str, year: int, max_load: float):
        super().__init__(brand, model, year)
        self.max_load = max_load

    def get_info(self):
        return f"{self.brand} {self.model}, {self.year}, {self.max_load}, {self.speed}"

    def move(self, distance: float):
        base = super().move(distance)
        return (f" {base}")
