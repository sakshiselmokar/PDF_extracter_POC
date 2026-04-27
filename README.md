# PDF Extract POC

A simple Proof of Concept (POC) for extracting data from PDF files using Python.

## 🚀 Features

- Extract text from PDF (text-based)
- OCR support for scanned PDFs
- Basic structured data extraction (Name, Email, Phone)
- Modular and scalable code structure

## 📁 Project Structure

```
pdf_extract_poc/
│── main.py
│── extractor/
│   │── pdf_reader.py
│   │── ocr_reader.py
│   │── parser.py
│── utils/
│   │── file_handler.py
│── data/
│── requirements.txt
```

## ⚙️ Setup

### 1. Clone repo

```
git clone <your-repo-url>
cd pdf_extract_poc
```

### 2. Create virtual environment

```
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3. Install dependencies

```
pip install -r requirements.txt
````

### 4. Install Tesseract (for OCR)

Download and install Tesseract OCR:
https://github.com/tesseract-ocr/tesseract

Update path in code:
```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
````

## ▶️ Run

Place PDFs inside `data/` folder and run:

```
python main.py
```

## 📌 Output

* Extracted text preview
* Structured fields:

  * Name
  * Email
  * Phone

## ⚠️ Limitations

* OCR accuracy depends on PDF quality
* Regex-based parsing is basic
* No advanced NLP or layout understanding yet

## 🔮 Future Improvements

* Better OCR preprocessing
* NLP-based entity extraction
* Table extraction
* Integration with LLMs (RAG pipeline)

---
## 👩‍💻 Author

Sakshi Selmokar