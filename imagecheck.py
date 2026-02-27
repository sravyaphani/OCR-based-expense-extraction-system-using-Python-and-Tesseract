import cv2
import pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = \
r"C:\Users\pappu\OneDrive\Desktop\Sravya Project\Tesseract-OCR\tesseract.exe"


def extract_text(image_path):
    img = cv2.imread(image_path)

    if img is None:
        print("Image not loaded. Check path.")
        return ""

    print("Image loaded successfully.")

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)

    pil_image = Image.fromarray(thresh)

    text = pytesseract.image_to_string(pil_image)

    return text


if __name__ == "__main__":
    image_path = r""C:\Users\pappu\OneDrive\Desktop\Sravya Project\ExpenseEase\Images\WhatsApp Image 2026-02-26 at 15.05.43.jpeg""

    extracted_text = extract_text(image_path)

    print("Extracted Text:\n")
    print(extracted_text)
