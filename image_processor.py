from PIL import ImageFilter, ImageDraw, ImageFont, ImageOps, Image

def _load_font(size=18):
    # Пытаемся взять системный шрифт с кириллицей; если нет — берём дефолтный
    try:
        return ImageFont.truetype("arial.ttf", size)
    except:
        try:
            return ImageFont.truetype("C:/Windows/Fonts/arial.ttf", size)
        except:
            return ImageFont.load_default()

class ImageProcessor:
    def __init__(self, image):
        self.image = image

    # Вариант 2: Ч/Б + текст в верхнем левом "Вариант 2"
    def bw_and_text(self):
        self.image = self.image.convert("L")
        draw = ImageDraw.Draw(self.image)
        font = _load_font(18)
        draw.text((10, 10), "Вариант 2", font=font, fill="black")
