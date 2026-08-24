from pathlib import Path

import pytesseract
from PIL import Image

TESSERACT_PATH = Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe")
if TESSERACT_PATH.exists():
    pytesseract.pytesseract.tesseract_cmd = str(TESSERACT_PATH)


def extract_image_text(path):
    with Image.open(path) as image:
        text = pytesseract.image_to_string(image)
    return " ".join(text.split())
