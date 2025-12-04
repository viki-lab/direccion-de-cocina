import sys
from PyPDF2 import PdfReader

if len(sys.argv) != 2:
    print("Uso: python pdf_to_text.py <archivo_pdf>")
    sys.exit(1)

pdf_path = sys.argv[1]

try:
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    
    txt_path = pdf_path.replace('.pdf', '.txt')
    with open(txt_path, 'w', encoding='utf-8') as f:
        f.write(text)
    
    print(f"Texto extraído a {txt_path}")
except Exception as e:
    print(f"Error al procesar el PDF: {e}")