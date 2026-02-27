import pytesseract

pytesseract.pytesseract.tesseract_cmd = \
r"C:\Users\pappu\OneDrive\Desktop\Sravya Project\Tesseract-OCR\tesseract.exe"

print("Tesseract Version:")
print(pytesseract.get_tesseract_version())
