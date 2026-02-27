from extractor import extract_total, extract_date, extract_store_name
from extractor import extract_total
from text_cleaner import clean_text
import cv2
import pytesseract
from PIL import Image

# ✅ Set Tesseract executable path
pytesseract.pytesseract.tesseract_cmd = \
r"C:\Users\pappu\OneDrive\Desktop\Sravya Project\Tesseract-OCR\tesseract.exe"


def extract_text(image_path):
    # Load image
    img = cv2.imread(image_path)

    if img is None:
        print("❌ Image not loaded. Check path.")
        return ""

    print("✅ Image loaded successfully.")

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Resize image (improves OCR accuracy for small text)
    gray = cv2.resize(gray, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

    # Remove noise
    gray = cv2.GaussianBlur(gray, (5, 5), 0)

    # Apply adaptive threshold (better for uneven lighting)
    thresh = cv2.adaptiveThreshold(
        gray,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        11,
        2
    )

    # Convert OpenCV image to PIL format
    pil_image = Image.fromarray(thresh)

    # Tesseract configuration
    custom_config = r'--oem 3 --psm 6'

    # Extract text
    text = pytesseract.image_to_string(pil_image, config=custom_config)

    return text


# ✅ Main block
if __name__ == "__main__":

    image_path = r"C:\Users\pappu\OneDrive\Desktop\Sravya Project\ExpenseEase\Images\WhatsApp Image 2026-02-26 at 15.05.43.jpeg"

    extracted_text = extract_text(image_path)

cleaned_text = clean_text(extracted_text)

store_name = extract_store_name(cleaned_text)

total_amount = extract_total(cleaned_text)

date_value = extract_date(cleaned_text)

print("\n📄 Cleaned Text:\n")
print(cleaned_text)

print("\n🏪 Extracted Store Name:")
print(store_name if store_name else "⚠ Store not found")

print("\n💰 Extracted Total Amount:")
print(total_amount if total_amount else "⚠ Total not found")

print("\n📅 Extracted Date:")
print(date_value if date_value else "⚠ Date not found")

