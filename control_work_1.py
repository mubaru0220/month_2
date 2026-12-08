class Animal:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name

    def get_age(self):
        return self.__age

    def set_age(self, age):
        self.__age = age

    def make_sound(self):
        print('Жевотное издает звук')

class Sheep(Animal):
    def make_sound(self):
        print('Овца издает звук "Beee"')

class Wolf(Animal):
    def make_sound(self):
        print('Волк издает звук "Woo"')


sheep1 = Sheep('Шон', 4)
wolf1 = Wolf('Алукард', 3)

sheep1.make_sound()
wolf1.make_sound()

print(f'Овца: {sheep1.get_name()}, Возраст: {sheep1.get_age()}')
print(f'Волк: {wolf1.get_name()}, Возраст: {wolf1.get_age()}')

sheep1.set_name('Биба')
sheep1.set_age(7)

wolf1.set_name('Боба')
wolf1.set_age(8)

print(f'Овца: {sheep1.get_name()}, Возраст: {sheep1.get_age()}')
print(f'Волк: {wolf1.get_name()},  Возраст: {wolf1.get_age()}')
