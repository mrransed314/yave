import sys

try:
    from docx import Document
except ImportError:
    print("python-docx not installed")
    sys.exit(1)

try:
    doc = Document("c:/Users/andres/Desktop/info/yave/_YAVE APP v2.docx")
    text = []
    for para in doc.paragraphs:
        if para.text.strip():
            text.append(para.text)
    print("\n".join(text))
except Exception as e:
    print(f"Error reading DOCX: {e}")
