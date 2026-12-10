from models.vehicle import Vehicle

class Motorcycle(Vehicle):
    def __init__(self, brand: str, model: str, year: int, has_sidecar: bool):
        super().__init__(brand, model, year)
        self.has_sidecar = has_sidecar

    def get_info(self):
        return f"{self.brand} {self.model}, {self.year}, {self.has_sidecar}, {self.speed}"

    def move(self, distance: float):
        base = super().move(distance)
        return(f"{base}")