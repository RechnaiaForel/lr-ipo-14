from image_handler import ImageHandler
from image_processor import ImageProcessor

def run_variant2(path):
    print(f"[Вариант 2] Входной файл: {path}")
    handler = ImageHandler(path)
    handler.rotate_90()
    handler.crop_150()
    processor = ImageProcessor(handler.image)
    processor.bw_and_text()
    handler.image.show()
    handler.save("variant2_result.png")
    print("[Вариант 2] Сохранено: variant2_result.png")

if __name__ == "__main__":
    # Обрабатываем изображение по Варианту 2
    run_variant2("image_1.jpg")
