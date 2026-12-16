from functools import lru_cache
from PIL import Image
import numpy as np
from rapidocr_onnxruntime import RapidOCR


@lru_cache(maxsize=1)
def get_reader():
    return RapidOCR(intra_op_num_threads=2, inter_op_num_threads=1)


def read_image(image):
    image = image.convert('RGB')
    image.thumbnail((1600, 1600))
    # RapidOCR accepts OpenCV BGR arrays.
    pixels = np.array(image)[:, :, ::-1].copy()
    results, _ = get_reader()(pixels)
    return '\n'.join(item[1] for item in (results or []))


def read_pdf_page(data, page_number):
    import fitz
    with fitz.open(stream=data, filetype='pdf') as document:
        page = document[page_number]
        pixmap = page.get_pixmap(dpi=150, alpha=False)
        image = Image.frombytes('RGB', (pixmap.width, pixmap.height), pixmap.samples)
    return read_image(image)
