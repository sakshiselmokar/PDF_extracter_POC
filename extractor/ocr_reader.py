import pytesseract
import cv2
from PIL import Image
import numpy as np
import pdfplumber


# Set path (Windows only)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe" 


def preprocess_image(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)
    return thresh


def extract_text_from_image(image):
    processed = preprocess_image(image)
    text = pytesseract.image_to_string(processed)
    return text


def extract_ocr_from_pdf(file_path):
    text = ""

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            img = page.to_image(resolution=300)
            pil_img = img.original
            open_cv_image = np.array(pil_img)

            page_text = extract_text_from_image(open_cv_image)
            text += page_text

    return text