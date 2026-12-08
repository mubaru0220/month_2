class Person:
    def __init__(self, name, birth_date):
        self.name = name
        self.birth_date = birth_date

    def introduce(self):
        print(f"Привет, Меня зовут {self.name}, родился {self.birth_date}")


class Classmate(Person):
    def __init__(self, name, birth_date, group_name):
        super().__init__(name, birth_date)
        self.group_name = group_name

    def introduce(self):
        super().introduce()
        print(f"Я учусь в группе {self.group_name}")


class Friend(Person):
    def __init__(self, name, birth_date, hobby):
        super().__init__(name, birth_date)
        self.hobby = hobby

    def introduce(self):
        super().introduce()
        print(f"Моё хобби: {self.hobby}")


class BestFriend(Friend):
    def __init__(self, name, birth_date, hobby, shared_memory):
        super().__init__(name, birth_date, hobby)
        self.shared_memory = shared_memory

    def introduce(self):
        super().introduce()
        print(f"Мы вместе {self.shared_memory}")

person1 = Person("Меня зовут Байэл", "15.04.2002")

classmate1 = Classmate("Азамат, я его одноклассник", "12.05.2005", "6-b")
classmate2 = Classmate("Али, я его одноклассник", "20.08.2004", "6-b")

friend1 = Friend("Алмаз, я его друг", "05.12.2000", "хобихорсинг")
friend2 = Friend("Бек, я его друг", "15.03.2003", "бокс")

best_friend1 = BestFriend("Саша, я лучший друг Алмаза", "20.02.2006", "альпинизм", "катались на санях")

person1.introduce()
print()
classmate1.introduce()
classmate2.introduce()
print()
friend1.introduce()
friend2.introduce()
print()
best_friend1.introduce()
print()

people = [person1, classmate1, classmate2, friend1, friend2, best_friend1]
for person in people:
    person.introduce()