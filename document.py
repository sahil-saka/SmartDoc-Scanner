from io import BytesIO
from PIL import Image
from pypdf import PdfReader


def read_document(filename, data, progress=None):
    extension = filename.rsplit('.', 1)[-1].lower()
    if extension == 'pdf':
        return read_pdf(data, progress)
    if extension in ('jpg', 'jpeg', 'png'):
        from ocr import read_image
        return read_image(Image.open(BytesIO(data))), 'Deep learning OCR'
    return data.decode('utf-8-sig'), 'Text file'


def read_pdf(data, progress=None):
    reader = PdfReader(BytesIO(data))
    pages = []
    used_ocr = False
    for number, page in enumerate(reader.pages):
        if progress:
            progress(f'Reading page {number + 1} of {len(reader.pages)}')
        text = page.extract_text() or ''
        if not text.strip():
            from ocr import read_pdf_page
            if progress:
                progress(f'OCR: scanning page {number + 1} of {len(reader.pages)}')
            text = read_pdf_page(data, number)
            used_ocr = True
        pages.append(text)
    method = 'PDF extraction + OCR' if used_ocr else 'PDF text extraction'
    return '\n\n'.join(pages), method
