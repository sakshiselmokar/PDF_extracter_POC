from extractor.pdf_reader import extract_with_pdfplumber
from utils.file_handler import get_pdf_files
from extractor.ocr_reader import extract_ocr_from_pdf


DATA_PATH = "data/"

def main():
    pdf_files = get_pdf_files(DATA_PATH)

    for pdf in pdf_files:
        print(f"\nProcessing: {pdf}")
        text = extract_with_pdfplumber(pdf)
 # fallback if empty or poor text
        if not text.strip():
            print("Using OCR...")
            text = extract_ocr_from_pdf(pdf)
        print("Extracted Preview:")
        print(text[:500])  # preview first 500 chars
        from extractor.parser import extract_email, extract_phone, extract_name

        # after extracting text

        name = extract_name(text)
        email = extract_email(text)
        phone = extract_phone(text)

        print("\nStructured Data:")
        print(f"Name: {name}")
        print(f"Email: {email}")
        print(f"Phone: {phone}")

if __name__ == "__main__":
    main()



