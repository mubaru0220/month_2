class Flying:
    def fly(self):
        print("умеют летать")

class Swimming:
    def swim(self):
        print("умеют плавать")

class Duck(Flying, Swimming):
    pass


# Миксин - обьекты не создает, он как родитель от которого наследуются
class InfoMixin:
    def show_info(self):
        print(self.get_info())


class ObjectWithName:
    def __init__(self, name):
        self.name = name


class Product(InfoMixin, ObjectWithName):
    def get_info(self):
        return f"Товар: {self.name}"


class Room(InfoMixin, ObjectWithName):
    def get_info(self):
        return f"Помещение: {self.name}"


Product("Куртка").show_info()
Room("Аудитория 4/3").show_info()

donald = Duck()