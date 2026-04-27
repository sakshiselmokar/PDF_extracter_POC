import pytesseract
import cv2
import numpy as np
import pdfplumber

# ⚠️ Set this path for Windows
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe" 


def preprocess_image(pil_img):
    # Convert to numpy grayscale
    img = np.array(pil_img)

    # Denoise
    img = cv2.fastNlMeansDenoising(img, None, 30, 7, 21)

    # Adaptive threshold
    thresh = cv2.adaptiveThreshold(
        img,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        31,
        2
    )

    # Morphological cleaning
    kernel = np.ones((1, 1), np.uint8)
    cleaned = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)

    return cleaned


def extract_ocr_from_pdf(file_path):
    text = ""

    with pdfplumber.open(file_path) as pdf:
        for i, page in enumerate(pdf.pages):
            pil_img = page.to_image(resolution=400).original.convert("L")

            processed = preprocess_image(pil_img)

            # Debug image (optional)
            cv2.imwrite(f"debug_page_{i}.png", processed)

            custom_config = r'--oem 3 --psm 6 -l eng'
            page_text = pytesseract.image_to_string(processed, config=custom_config)

            text += page_text + "\n"

    return text