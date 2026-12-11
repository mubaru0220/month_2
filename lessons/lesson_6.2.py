class Animal:
    def move(self):
        print("Животное двигается")

class Flying(Animal):
    def move(self):
        print("умею летать")

class Swimming(Animal):
    def move(self):
        print("умею плавать")

class Duck(Flying, Swimming):
    def move(self):
        print("утка летает и плавает")
        super().move()

#MRO - method resolution order - порядок поиска метода
print(Duck.__mro__)

donald = Duck()
donald.move()