from abc import ABC, abstractmethod

class Vehicle(ABC):

    def __init__(self, brand: str, model: str, year: int):
        self.brand = brand
        self.model = model
        self.year = year
        self._speed = 0

    @property
    def speed(self):
        return self._speed

    @speed.setter
    def speed(self, value: float):
        if value < 0:
            raise ValueError("Скорость не может быть меньше 0")
        self._speed = value

    @abstractmethod
    def move(self, distance: float):
        if self.speed <= 0:
            return f"Расстояние {distance} не преодолеть тк скорость 0"

        time = distance / self.speed
        return (f"Дистанция {distance} преодолена за {time} ч")

    def accelerate(self, value: float):
        self._speed += value

    def brake(self, value: float):
        self._speed = max(0, self._speed - value)

    def stop(self):
        self._speed = 0

    def get_info(self):
        return f"{self.brand}, {self.model}, {self.year}, {self._speed}"

    def __str__(self):
        return f"{self.brand} {self.model} {self.year}, скорость: {self.speed} км/ч"