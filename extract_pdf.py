import sys
import glob

# Find the PDF file
pdf_files = glob.glob("c:/Users/andres/Desktop/info/yave/*YAVE*APP*.pdf")
if not pdf_files:
    print("PDF not found")
    sys.exit(1)

pdf_path = pdf_files[0]
print(f"Reading {pdf_path}")

try:
    from pypdf import PdfReader
except ImportError:
    try:
        from PyPDF2 import PdfReader
    except ImportError:
        print("No PDF library found (pypdf or PyPDF2)")
        sys.exit(1)

try:
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    print("--- START CONTENT ---")
    print(text)
    print("--- END CONTENT ---")
except Exception as e:
    print(f"Error reading PDF: {e}")
