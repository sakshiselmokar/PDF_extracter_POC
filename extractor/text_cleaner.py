import re


def clean_ocr_text(text):
    # Remove weird characters
    text = re.sub(r'[^A-Za-z0-9@.+\-\n ]', '', text)

    # Normalize spacing
    text = re.sub(r'\s+', ' ', text)

    # Fix common OCR mistakes
    replacements = {
        "Al/ML": "AI/ML",
        "Git-Hub": "GitHub",
        "Emai1": "Email",
        "|": "",
    }

    for k, v in replacements.items():
        text = text.replace(k, v)

    return text.strip()