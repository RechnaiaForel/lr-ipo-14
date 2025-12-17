from PIL import Image
import datetime
import os

class ImageHandler:
    def __init__(self, path):
        if not os.path.exists(path):
            raise FileNotFoundError(f"Файл не найден: {path}")
        self.image = Image.open(path)

    def save(self, filename="output.png"):
        self.image.save(filename)

    # Вариант 2: rotate + crop 150x150
    def rotate_90(self):
        self.image = self.image.rotate(90, expand=True)

    def crop_150(self):
        self.image = self.image.crop((0, 0, 150, 150))
