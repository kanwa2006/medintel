# FILE: modules/ocr_report_parser.py
import re
from pypdf import PdfReader       # pure‑python, no cryptography
from PIL import Image
import pytesseract
import io

def extract_text(uploaded_file):
    """
    Return raw text from an uploaded PDF or image.
    `uploaded_file` is a Streamlit UploadedFile (bytes in memory).
    """
    data = uploaded_file.read()
    if uploaded_file.type == "application/pdf":
        reader = PdfReader(io.BytesIO(data))
        return "\n".join(page.extract_text() or "" for page in reader.pages)

    # else: image branch
    img = Image.open(io.BytesIO(data))
    return pytesseract.image_to_string(img)

def parse_lab_values(text: str):
    """Tiny regex demo – extend as needed."""
    values = {}
    m = re.search(r"\bHemoglobin\s*[:\-]?\s*([0-9.]+)", text, re.I)
    if m:
        values["Hemoglobin"] = float(m.group(1))
    m = re.search(r"\bGlucose\s*[:\-]?\s*([0-9.]+)", text, re.I)
    if m:
        values["Glucose"] = float(m.group(1))
    return values
