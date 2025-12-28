# app/pdf_utils.py
import pdfplumber

def extract_text_from_pdf(file):
    try:
        with pdfplumber.open(file) as pdf:
            text = " ".join(page.extract_text() or "" for page in pdf.pages)
        return text.strip()
    except Exception:
        return ""
