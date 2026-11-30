import pdfplumber
import pytesseract
from PIL import Image

# 🔴 IMPORTANT: Path to Tesseract on Windows
# After installing Tesseract, this is usually correct.
# If you get a "tesseract not found" error, check this path.
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_text_from_pdf(pdf_file):
    """Extract text from a PDF file using pdfplumber."""
    text = ""
    try:
        with pdfplumber.open(pdf_file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print(f"PDF extraction error: {e}")
    return text


def extract_text_from_image(image_file):
    """Extract text from an image using Tesseract OCR."""
    try:
        image = Image.open(image_file)
        # Convert to RGB to avoid issues with RGBA/palette images
        if image.mode != "RGB":
            image = image.convert("RGB")
        text = pytesseract.image_to_string(image)
        return text
    except Exception as e:
        print(f"OCR error: {e}")
        return ""


def extract_text(uploaded_file):
    """Route to the correct extractor based on file type."""
    name = uploaded_file.name.lower()
    if name.endswith(".pdf"):
        return extract_text_from_pdf(uploaded_file)
    return extract_text_from_image(uploaded_file)