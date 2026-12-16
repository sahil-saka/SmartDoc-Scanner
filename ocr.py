from functools import lru_cache
from PIL import Image
import numpy as np


@lru_cache(maxsize=1)
def get_reader():
    import easyocr
    return easyocr.Reader(['en'], gpu=False)


def read_image(image):
    image = image.convert('RGB')
    results = get_reader().readtext(np.array(image), detail=0, paragraph=True)
    return '\n'.join(results)


def read_pdf_page(data, page_number):
    import fitz
    with fitz.open(stream=data, filetype='pdf') as document:
        page = document[page_number]
        pixmap = page.get_pixmap(dpi=200, alpha=False)
        image = Image.frombytes('RGB', (pixmap.width, pixmap.height), pixmap.samples)
    return read_image(image)
