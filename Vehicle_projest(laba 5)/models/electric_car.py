from models.vehicle import Vehicle

class Electir_car(Vehicle):
    def __init__(self, brand: str, model: str, year: int, battery: int):
        super().__init__(brand, model, year)
        self.battery = int(battery)

    def move(self, distance: int):
        base = super().move(distance)
        return(f"{base}")

    def get_info(self):
        base_info = super().get_info()
        return(f"{base_info}, Заряд: {self.battery}")


