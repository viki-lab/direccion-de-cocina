import sys
from docx import Document

if len(sys.argv) != 2:
    print("Uso: python docx_to_text.py <archivo_docx>")
    sys.exit(1)

docx_path = sys.argv[1]

try:
    doc = Document(docx_path)
    text = ""
    for para in doc.paragraphs:
        text += para.text + "\n"
    
    txt_path = docx_path.replace('.docx', '.txt')
    with open(txt_path, 'w', encoding='utf-8') as f:
        f.write(text)
    
    print(f"Texto extraído a {txt_path}")
except Exception as e:
    print(f"Error al procesar el DOCX: {e}")