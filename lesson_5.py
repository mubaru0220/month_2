class Visitor:
    #атрибут класса
    organisation_name = 'Geecks'
    counter = 0

    def __init__(self, name):
        if not Visitor.validate_name(name):
            raise ValueError('Имя не должно быть пустым')
        self.name = name
        Visitor.counter += 1

    def introduce(self):
        print(f'Привет меня зовут {self.name}, я посетил {Visitor.organisation_name}')

    @classmethod
    def get_counter(cls):
        return cls.counter

    # Альтернативный конструктор
    @classmethod
    def from_text(cls, text):
        return cls(text.strip())

    @staticmethod
    def validate_name(name):
        if name.strip():
         return True
        return False


print(Visitor.counter)
igor = Visitor('Igor')
almaz = Visitor.from_text('     Almaz     ')
print(Visitor.counter)
almaz.introduce()
print(almaz.name == almaz.name.strip())
print(Visitor.get_counter())