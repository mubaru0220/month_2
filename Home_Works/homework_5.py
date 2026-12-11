class Contact:
    def __init__(self, name, phone_number):
        self.name = name
        self.phone_number = phone_number

    @staticmethod
    def validate_phone_number(phone_number):
        if len(phone_number) == 10 and phone_number.isdigit():
            return True
        return False


class Contactlist:
    all_contacts = []

    @classmethod
    def add_contact(cls, name, phone_number):
        if not Contact.validate_phone_number(phone_number):
            raise ValueError("Номер телефона должен содержать ровно 10 цифр!")

        contact = Contact(name, phone_number)
        cls.all_contacts.append(contact)

        print(f"Контакт: {name} добавлен")


contactslist = Contactlist()

contactslist.add_contact("Вася Пупкин", "0700100200")
contactslist.add_contact("Виктор Цой", "0500123456")

for contact in contactslist.all_contacts:
    print(contact.name, contact.phone_number)

contactslist.add_contact("John Doe", "5551234")