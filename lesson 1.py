# Класс - шаблон (чертеж), по которому создаются обьекты;
# сам класс обьектов не создает

class Car:
    # Методы:
    # Initialize - конструктор, инициализатор
    # Python вызывает конструктор САМ при Car(...)
    def __init__(self, marka, color):
        # Свойства обьекта
        # self - свм создаваемый обьект; Python подставляет его неявно
        # поэтому при вызове передаем только marka и color
        # слева self.marka - атрибут обьекта, справа marka - параметр;
        # у каждого обьекта свой набор значений атрибутов
        self.marka = marka
        self.color = color
        print(f'в конструкторе: {self}')

    # метод - функция внутри класса; через self он видит атрибуты
    # именно своего обьекта: код один, а данные у обектов разные
    def drive_to(self, destination):
        # self.model = 'X5'  не желательно так
        print(f'Машина марки {self.marka} едет в сторону {destination}')

    def change_color(self, new_color):
        self.color = new_color

car1 = Car("BMW", "black")
car2 = Car("Audi", "silver")
print(car1, car2)
print(f'Car 1: {car1.color}, {car1.marka}')
print(f'Car 2: {car2.color}, {car2.marka}')
print(type(car1))
car2.drive_to('Токмок')
car1.color = ('white')
print(f'Car 1: {car1.color}, {car1.marka}')
car1.change_color('black')
car2.horse_power = 100  #не желательно
print(f'Car 2: {car2.horse_power}, {car2.marka}')
# print(f'Car 1: {car1.horse_power}, {car1.marka}')


# Создать класс для персонажа игры и 1-2 обьекта на его основе
# Добавить метод attack в котором у героя уменьшается энергия

class GameCharacter:
    def __init__(self, name, power, energy=0):
        self.name = name
        self.energy = energy
        self.power = power

    def attack(self,):
        # self.monster = monster
        if self.energy > 10:
            self.energy -= 10
            print(f'{self.name} атакует с мощью {self.power}')
        else:
            print('Энергии не достаточно, вам нужно отдохнуть')

    def break_down(self):
        print(f'{self.name} отдыхает')
        self.energy = 100


character1 = GameCharacter('Steve', 7,)
character2 = GameCharacter('Alex', 10,)

print(f'name: {character1.name}, power: {character1.power}, energy: {character1.energy}')
print(f'name: {character2.name}, power: {character2.power}, energy: {character2.energy}')

character1.attack()
character2.attack()

character1.break_down()
character2.break_down()

character1.attack()
character2.attack()