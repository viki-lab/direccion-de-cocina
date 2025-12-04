import os
import subprocess
import shutil

# Función para convertir PDF a TXT iuytgiuyg
def convertir_pdf_a_txt(pdf_path, txt_path):
    try:
        subprocess.run(['python', 'pdf_to_text.py', pdf_path, txt_path], check=True)
        print(f"Convertido {pdf_path} a {txt_path}")
    except subprocess.CalledProcessError as e:
        print(f"Error convirtiendo {pdf_path}: {e}")


# Función para convertir DOCX a TXT
def convertir_docx_a_txt(docx_path, txt_path):
    try:
        subprocess.run(['python', 'docx_to_text.py', docx_path, txt_path], check=True)
        print(f"Convertido {docx_path} a {txt_path}")
    except subprocess.CalledProcessError as e:
        print(f"Error convirtiendo {docx_path}: {e}")

# Función para procesar una carpeta
def procesar_carpeta(carpeta, tipo):
    for root, dirs, files in os.walk(carpeta):
        for file in files:
            file_path = os.path.join(root, file)
            if tipo == 'pdf' and file.endswith('.pdf'):
                txt_path = file_path.replace('.pdf', '.txt')
                if not os.path.exists(txt_path):
                    convertir_pdf_a_txt(file_path, txt_path)
            elif tipo == 'docx' and file.endswith('.docx'):
                txt_path = file_path.replace('.docx', '.txt')
                if not os.path.exists(txt_path):
                    convertir_docx_a_txt(file_path, txt_path)

# Función para crear carpetas para nuevas unidades/tareas
def crear_carpetas(base_path):
    for root, dirs, files in os.walk(base_path):
        for file in files:
            # Detectar patrón como UD1_ o Tarea1_
            if '_' in file:
                prefix = file.split('_')[0]
                subfolder = os.path.join(root, prefix)
                if not os.path.exists(subfolder):
                    os.makedirs(subfolder)
                    print(f"Creada carpeta {subfolder}")
                    # Mover archivo a subfolder
                    shutil.move(os.path.join(root, file), os.path.join(subfolder, file))
                    print(f"Movido {file} a {subfolder}")

# Procesar Estudio para PDFs
procesar_carpeta('Grado_Superior_Direccion_Cocina', 'pdf')

# Procesar Tareas para DOCX
procesar_carpeta('Grado_Superior_Direccion_Cocina', 'docx')

# Crear carpetas en Estudio y Tareas
crear_carpetas('Grado_Superior_Direccion_Cocina')

print("Procesamiento completado.")