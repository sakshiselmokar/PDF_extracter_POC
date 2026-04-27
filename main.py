from extractor.pdf_reader import extract_with_pdfplumber
from extractor.ocr_reader import extract_ocr_from_pdf
from extractor.parser import extract_email, extract_phone, extract_name
from extractor.text_cleaner import clean_ocr_text
from utils.file_handler import get_pdf_files

DATA_PATH = "data/"


def main():
    pdf_files = get_pdf_files(DATA_PATH)

    for pdf in pdf_files:
        print(f"\nProcessing: {pdf}")

        # Step 1: Try normal extraction
        text = extract_with_pdfplumber(pdf)

        # Step 2: Smart fallback to OCR
        if not text.strip() or len(text) < 100:
            print("Using OCR...")
            text = extract_ocr_from_pdf(pdf)
            text = clean_ocr_text(text)

        print("\nExtracted Preview:")
        print(text[:500])

        # Step 3: Structured extraction
        name = extract_name(text)
        email = extract_email(text)
        phone = extract_phone(text)

        print("\nStructured Data:")
        print(f"Name: {name}")
        print(f"Email: {email}")
        print(f"Phone: {phone}")


if __name__ == "__main__":
    main()