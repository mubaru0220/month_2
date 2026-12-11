"""Наследование"""

# Родительский класс, суперкласс, предок
# class Car:
#     def __init__(self, marka, color):
#         self.marka = marka
#         self.color = color
#
#     def drive_to(self, destination):
#         print(f'Машина марки {self.marka} едет в сторону {destination}')
#
#     def change_color(self, new_color):
#         self.color = new_color

from lessons.lesson_1 import Car


# Дочерние классы, потомки, подкласс
class ElectroCar(Car):
    def __init__(self, marka, color, battery=0):
        super().__init__(marka, color)
        self.battery = battery

    # переопределение
    def drive_to(self, destination):
        if self.battery > 10:
            # super().drive_to(destination)
            self.battery -= 10
            print(f'Электро-Машина марки {self.marka} едет в сторону {destination}')
        else:
            print(f'Мало заряда, не могу поехать в {destination}')

    # новый метод
    def charge_battery(self):
        print('Идет заряд ...')
        self.battery = 100



class SportCar(Car):
    pass

tesla = ElectroCar('tesla', 'blue')
print(tesla.marka, tesla.color, tesla.battery)
tesla.drive_to('Бишкек')
tesla.charge_battery()
tesla.drive_to('Бишкек')

# Полиморфизм
car1 = Car('mercedes', 'blue')
ferrari = SportCar('ferrari', 'red')

tesla.drive_to(destination='Манас')
car1.drive_to(destination='Манас')
ferrari.drive_to(destination='Манас')

vehicles = [tesla, car1, ferrari]
for v in vehicles:
    v.drive_to('Манас')
