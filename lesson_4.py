from abc import ABC, abstractmethod
"""Абстракция"""

#Абстрактный класс
class Notification(ABC):
    @abstractmethod
    def send(self, message):
        pass

#Конкретные классы
class TelegramNotification(Notification):
    #Реализация абстрактного метода
    def send(self, message):
        print(f'Уведомление через тг: {message}')


tg_noti1 = TelegramNotification()
tg_noti1.send('привет')