from abc import ABC, abstractmethod

class File(ABC):
    @abstractmethod
    def open_file(self):
        pass

    def get_file_info(self):
        pass


class TextFile(File):
    def open_file(self):
        print('Открытие текстового файла: ')
        print('Вы зачислены!')

    def get_file_info(self):
        print('Info: Текстовый файл (.txt)')


class ImageFile(File):
    def open_file(self):
        print(f'Открытие файла, вывод изображения: ')
        print(' // _//  ')
        print('( o.o )')
        print(' > ^ < ')

    def get_file_info(self):
        print(f'Info: Изображение (.png)')


class AudioFile(File):
    def open_file(self):
        print('Открытие аудиофайла: ')
        print(' ---Воспроизводится аудиофайл--- ')

    def get_file_info(self):
        print('Info: Аудиофайл mp3')


class VideoFile(File):
    def open_file(self):
        print('Открытие видеофайла: ')
        print(' ===Воспроизводится видеофайл=== ')

    def get_file_info(self):
        print('Info: Видеофайл mp4')

files = [
    TextFile(),
    ImageFile(),
    AudioFile(),
    VideoFile(),
]

for file in files:
    file.open_file()
    file.get_file_info()

# file = File()
#
# Когда создал обьект File выдало ошибку TypeError,
# так как это абстрактный файл его нельзя вызвать,
# от него можно только наследоваться.

# Если реализовать только один метод так же выдаст ошибку
# так как не реализован второй обязательный метод