class Person:
    def __init__(self, name, birth_date, occupation, higher_education):
        self.name = name
        self.birth_date = birth_date
        self.occupation = occupation
        self.higher_education = higher_education

    def introduce(self):
        if self.higher_education:
            education = 'есть'
        else:
            education = 'нет'

        print(
            f'Меня зовут {self.name}, '
            f'я родился {self.birth_date}, '
            f'по профессии {self.occupation}, '
            f'высшее образование {education}.'
        )


person1 = Person('Рустам', '11.05.2008', 'Официант', False)
person2 = Person('Аня', '21.09.2005', 'Финансист', False)
person3 = Person('Иван', '02.04.2002', 'Инженер', True)


print('Первый человек: ')
print(person1.name)
print(person1.birth_date)
print(person1.occupation)
print(person1.higher_education)

print('\nВторой человек: ')
print(person2.name)
print(person2.birth_date)
print(person2.occupation)
print(person2.higher_education)

print('\nТретий человек: ')
print(person3.name)
print(person3.birth_date)
print(person3.occupation)
print(person3.higher_education)


print('\nЗнакомство: ')
person1.introduce()
person2.introduce()
person3.introduce()
