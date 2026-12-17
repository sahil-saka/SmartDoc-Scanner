from io import BytesIO
from PIL import Image, ImageDraw, ImageFont
import fitz
from document import read_document
from classifier import classify_document, extract_keywords
from unittest.mock import patch, Mock
from summarizer import gemini_summary

text = 'The software application connects to a database through an API.'
with fitz.open() as pdf:
    page = pdf.new_page()
    page.insert_text((50, 50), text)
    data = pdf.tobytes()
extracted, method = read_document('test.pdf', data)
assert text in extracted and method == 'PDF text extraction'
assert classify_document(extracted) == 'Technical'
assert extract_keywords(extracted)
mock_response = Mock()
mock_response.ok = True
mock_response.json.return_value = {'candidates': [{'content': {'parts': [{'text': 'Example summary'}]}}]}
with patch('summarizer.requests.post', return_value=mock_response) as post:
    assert gemini_summary(extracted, 'test-key') == 'Example summary'
    assert post.call_args.kwargs['json']['contents'][0]['parts'][0]['text'] == extracted
image = Image.new('RGB', (900, 200), 'white')
font = ImageFont.truetype('DejaVuSans.ttf', 42)
ImageDraw.Draw(image).text((30, 50), 'SMARTDOC OCR TEST', font=font, fill='black')
buffer = BytesIO()
image.save(buffer, format='PNG')
extracted, method = read_document('test.png', buffer.getvalue())
assert 'SMARTDOC' in extracted.upper(), repr(extracted)
with fitz.open() as pdf:
    page = pdf.new_page(width=900, height=200)
    page.insert_image(page.rect, stream=buffer.getvalue())
    scanned = pdf.tobytes()
extracted, method = read_document('scan.pdf', scanned)
assert 'SMARTDOC' in extracted.upper() and 'OCR' in method, (extracted, method)
print('PASS: normal PDF, ML classification, keywords, mocked Gemini summary, image OCR and scanned PDF OCR')
