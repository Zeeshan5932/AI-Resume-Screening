import fitz  # PyMuPDF

def parse_resume(path):
    doc = fitz.open(path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text
