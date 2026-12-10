from models.vehicle import Vehicle


class Car(Vehicle):

    def __init__(self, brand: str, model: str, year: int, doors: int):
        super().__init__(brand, model, year)
        self.doors = doors

    def get_info(self):
        return f"{self.brand} {self.model}, {self.year}, {self.doors}, {self.speed}"

    def move(self, distance: float):
        base = super().move(distance)
        return(f"{base}")