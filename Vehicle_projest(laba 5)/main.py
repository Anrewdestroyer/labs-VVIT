from models.vehicle import Vehicle
from models.car import Car
from models.motorcycle import Motorcycle
from models.truck import Truck
from garage import Garage
from models.electric_car import Electir_car

def Number_2():
    print("№2")
    vehic1 = Vehicle("Ford", "Raptor", 2012)
    vehic2 = Vehicle("Ferrari", "GTS", 2008)
    print(vehic1.brand, vehic1.model, vehic1.year, vehic1._speed)

    print(vehic2.brand, vehic2.model, vehic2.year, vehic2._speed)

    print("Объекты одинаковые:", vehic1 is vehic2)

def Number_3():
    print("№3")
    vehic = Vehicle("Toyota", "Mark2", 2004)
    vehic.accelerate(100)
    print("После ускорения:", vehic.get_info())

    vehic.brake(25)
    print("После замедления:", vehic.get_info())

def Number_4():
    print("№4")
    car = Vehicle("Lamborgini", "Urus", 2025)
    print("Начальная скорость", car.speed)

    car.accelerate(90)
    print("После ускорения:", car.speed)

    car.brake(30)
    print("После замедления:", car.speed)

    print("\nПопытка отрицательной скорости:")
    try:
        car.speed = -24
    except ValueError as error:
        print(f"Скорость поправлена корректно: {error}")

    print("Скорость осталась:", car.speed)

def Number_5():
    print("№5")
    car = Vehicle("Mitsubisi", "Evolution", 2015)
    car.accelerate(55)
    print("Вывод через str:", car)

def Number_6():
    print("№6")
    car = Car("Subaru", "Lancer", 2012, 4)
    print(car.get_info())

    car.accelerate(40)
    print(car.get_info())

    car.brake(30)
    print(car.get_info())

    print("\nВывод через str:")
    print(car)

def Number_7():
    print("№7")
    truck = Truck("Volvo", "FMX-500", 2022, 32)
    moto = Motorcycle("Yamaha", "YZF-R1", 2021, False)

    print("Информация о грузовике:")
    print(truck.get_info())

    print("Информация о мотоцикле:")
    print(moto.get_info())

    truck.accelerate(40)
    moto.accelerate(145)

    print("Скорость грузовика после разгона:")
    print(truck.get_info())

    print("Скорость мотоцикла после разгона:")
    print(moto.get_info())

def Number_8():
    print("№8")
    print("Попытка вызвать базовый абстрактный класс Vehicle:")
    try:
        c = Vehicle("Машина", "Летающая", 2010)
    except TypeError as error:
        print(f"Ошибка устранена: {error}")

    car = Car("Mercedes", "Cls", 2025, 2)
    car.accelerate(80)
    car.move(280)

    truck = Truck("Volvo", "FMX-500", 2023, 32)
    truck.accelerate(50)
    truck.move(150)

    moto = Motorcycle("Honda", "Dio", 2002, False)
    moto.accelerate(30)
    moto.move(210)
        
def Number_9():
    print("№9")

    car = Car("Toyota", "Camry", 2013, 4)
    moto = Motorcycle("Yamaha", "YZF-R1", 2010, False)
    truck = Truck("KAMAZ", "5490", 2019, 18)

    car.accelerate(80)
    truck.accelerate(50)
    moto.accelerate(120)

    vehicles = [car, truck, moto]

    for v in vehicles:

        print(f"Информация: {v.get_info()}")
        print(f"Путь: {v.move(4800)}")

def Number_10():
    print("№10")

    garage = Garage()

    car1 = Car("Ford", "Raptor", 2015, 4)
    car2 = Car("Ford", "Focus", 2021, 5)
    moto = Motorcycle("Ural", "Gear-Up", 2022, True)
    truck = Truck("Volvo", "FMX", 2023, 32)

    garage.add_vehicle(car1)
    garage.add_vehicle(car2)
    garage.add_vehicle(truck)
    garage.add_vehicle(moto)

    print("В гараже: ")
    garage.show_all()

    print("Поиск по марке(Ural): ")
    found = garage.find_by_brand("Ural")
    for item in found:
        print("Нашел: ", {item.get_info()})

    print("Удаление Ford Focus из гаража")
    garage.remove_vehicle(car2)

    print("Итоговое содержимое гаража: ")
    garage.show_all()

def Number_12():
    print("№12")

    electriccar = Electir_car("Tesla", "Model S", 2019, 150)

    electriccar.accelerate(125)

    print("Информация об объекте нового класса:")
    print(electriccar.get_info())

    print("Проверка метода move(): ")
    print(electriccar.move(250))

    print("Внос нового класса в гараж: ")
    garage = Garage()
    garage.add_vehicle(Car("Ford", "Fiesta", 2012, 2))
    garage.add_vehicle(electriccar)

    garage.show_all()


if __name__ == "__main__":
    Number_12()
